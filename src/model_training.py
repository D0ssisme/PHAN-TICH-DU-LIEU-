
"""Huấn luyện BRFSS 2024 trên phân hoạch cố định, chọn theo Average Precision."""

from pathlib import Path
from time import perf_counter
import hashlib
import json
import os
import platform
import warnings

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin, clone
from sklearn.dummy import DummyClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import (
    average_precision_score, confusion_matrix, f1_score, precision_recall_curve, roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, ParameterGrid, StratifiedKFold
from sklearn.pipeline import Pipeline
from threadpoolctl import threadpool_limits

from .preprocessing import (
    CLEAN_FEATURES, FEATURE_SETS, KEY, PARTITIONS, SPLIT_DTYPES, TARGET,
    build_experiment_pipeline, build_preprocessor, sha256,
)

SEED = 42
FOREST_JOBS = min(4, os.cpu_count() or 1)
ALGORITHMS = ('dummy_classifier','logistic_regression','decision_tree','random_forest','gaussian_nb')
NAMES = dict(zip(ALGORITHMS, ['DummyClassifier', 'Logistic Regression', 'Decision Tree', 'Random Forest', 'GaussianNB']))
BASE_PARAMS = {
    'dummy_classifier': {'strategy':'most_frequent','random_state':SEED},
    'logistic_regression': {'C':1.,'solver':'lbfgs','l1_ratio':0.,'max_iter':500},
    'decision_tree': {'criterion':'gini','max_depth':10,'min_samples_leaf':20},
    'random_forest': {'n_estimators':48,'max_depth':14,'min_samples_leaf':12,
                      'max_features':'sqrt','n_jobs':FOREST_JOBS},
    'gaussian_nb': {'var_smoothing':1e-9},
}
GRIDS = {
    'logistic_regression': [
        {'C':[.01,.1,1.,10.], 'solver':['lbfgs'], 'l1_ratio':[0.], 'max_iter':[500]},
        {'C':[.1,1.], 'solver':['liblinear'], 'l1_ratio':[1.], 'max_iter':[500]},
    ],
    'decision_tree': [
        {'criterion':['gini'],'max_depth':[7,12], 'min_samples_leaf':[25], 'min_samples_split':[50]},
        {'criterion':['entropy'],'max_depth':[14],'min_samples_leaf':[45],'min_samples_split':[90]},
    ],
    'random_forest': [
        {'n_estimators':[48],'max_depth':[10],'max_features':['sqrt'],'min_samples_leaf':[16]},
        {'n_estimators':[64],'max_depth':[17],'max_features':[.45],'min_samples_leaf':[18]},
    ],
    'gaussian_nb': {'var_smoothing':[1e-11,1e-9,1e-7,1e-5,1e-3]},
}
METRICS = ('accuracy','balanced_accuracy','precision','recall','specificity','f1','roc_auc','ap')
CLASS_COUNTS = ('tp','tn','fp','fn')

def dump_json(obj, path):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + '\n',
                          encoding='utf-8')

def verify_inputs(root):
    """Kiểm tra checksum, nhãn, khóa. Chỉ đọc cột nhãn của Testing."""
    processed = root / 'data/processed'
    config_path = processed / 'preprocessing_config.json'
    config = json.loads(config_path.read_text(encoding='utf-8'))
    split = root / config['split_assignments']
    split_config_path = split.with_name('split_config.json')
    split_config = json.loads(split_config_path.read_text(encoding='utf-8'))
    checks = []
    def check(name, condition, detail):
        if not condition:
            raise ValueError(f'{name}: {detail}')
        checks.append({'check':name,'passed':True,'detail':detail})

    check('Phân hoạch cố định', config['target']==TARGET and config['base_features']==CLEAN_FEATURES
          and config['keys']==KEY and config['key_dtypes']==SPLIT_DTYPES
          and config['random_state']==split_config['random_state']==SEED
          and config['ratios']==split_config['ratios']==dict(zip(PARTITIONS,[.70,.15,.15]))
          and config['split_sha256']==split_config['assignments_sha256']==sha256(split)
          and config['source_sha256']==split_config['source_sha256']==sha256(root / config['source']),
          'Kiểm tra cấu hình và SHA-256 của dữ liệu sạch, phân hoạch')
    prior = root / 'results/tables/05_preprocessing'
    leakage = pd.read_csv(prior / 'data_leakage_checks.csv')
    check('Giai đoạn 6 hoàn thành', len(leakage)==45 and leakage['passed'].all()
          and config['baseline']['output_columns']==53 and config['extended']['output_columns_fs01']==71,
          '45/45 kiểm tra; 53 chiều cơ sở, 71 chiều mở rộng')
    previous = pd.read_csv(prior / 'input_integrity.csv')
    paths = {root / r.file: r.sha256_after for r in previous.itertuples(index=False)}
    check('SHA-256 lịch sử Giai đoạn 6', len(paths)==17 and all(sha256(p)==h for p,h in paths.items()),
          '17 tệp đầu vào đã ghi nhận')
    for name in ('preprocessing_rules','imputation_parameters','feature_names','feature_set_configurations',
                 'feature_engineering_summary','class_balance_strategies','data_leakage_checks','input_integrity'):
        p = prior / f'{name}.csv'
        if pd.read_csv(p).empty:
            raise ValueError(f'Bảng tiền xử lý rỗng: {p.name}')
        paths[p] = sha256(p)
    fs = pd.read_csv(prior / 'feature_set_configurations.csv').set_index('configuration')
    check('FS01–FS04 khớp Giai đoạn 6',
          all(fs.at[code,'included'].split('; ')==list(cols) for code,cols in FEATURE_SETS.items()),
          'Giữ danh sách đặc trưng cơ sở')
    atomic = (config_path, split_config_path, split, root / config['source'], root / 'src/preprocessing.py',
              root / 'notebooks/05_preprocessing.ipynb', root / 'docs/preprocessing_summary.md')
    paths.update({p:sha256(p) for p in atomic})
    assignments = pd.read_csv(split, dtype=SPLIT_DTYPES).set_index(KEY, verify_integrity=True)
    datasets = {}
    summaries = []
    all_keys = []
    expected = {'Training':(309353,263287,46066),'Validation':(66290,56419,9871),'Testing':(66291,56419,9872)}
    for name in PARTITIONS:
        files = config['files'][name]
        data, meta = [processed / files[k] for k in ('dataset','metadata')]
        for key,path in [('dataset',data),('metadata',meta)]:
            paths[path] = sha256(path)
            check(f'SHA-256 {path.name}', paths[path]==files[f'{key}_sha256'], 'Khớp cấu hình đã khóa')
        check(f'Cột {name}', list(pd.read_csv(data,nrows=0))==[*CLEAN_FEATURES,TARGET],
              '16 đặc trưng và nhãn, không chứa trường kỹ thuật')
        frame = pd.read_csv(data,dtype={TARGET:'int8'},float_precision='round_trip',
                            usecols=[TARGET] if name=='Testing' else None)
        y = frame.pop(TARGET)
        metadata = pd.read_csv(meta,dtype=SPLIT_DTYPES)
        keys = pd.MultiIndex.from_frame(metadata[KEY])
        all_keys.append(metadata[KEY])
        n,n0,n1 = len(y),int(y.eq(0).sum()),int(y.eq(1).sum())
        check(f'Khóa, nhãn và căn hàng {name}', (n,n0,n1)==expected[name]
              and metadata['row_index'].tolist()==list(range(n)) and keys.is_unique
              and assignments['split'].reindex(keys).eq(name).all()
              and metadata['DIABETE4'].map({1:1,3:0}).eq(y).all(),
              f'{n} dòng; nhãn 0/1 = {n0}/{n1}')
        summaries.append({'split':name,'rows':n,'label_0':n0,'label_1':n1,'positive_pct':100*n1/n,
                          'base_features':len(CLEAN_FEATURES),
                          'role':'Chỉ kiểm tra toàn vẹn' if name=='Testing' else 'Fit và CV' if name=='Training'
                                 else 'So sánh mô hình và ngưỡng'})
        if name != 'Testing':
            datasets[name] = (frame,y,metadata)
    check('Khóa giữa các tập không giao nhau',
          len(assignments)==441934 and not pd.concat(all_keys).duplicated().any(), '441.934 khóa ghép')
    return datasets, pd.DataFrame(summaries), checks, paths

def specification(algorithm, stage, balance='original', fs='FS01', extended=False, **params):
    return {'algorithm':algorithm,'stage':stage,'balance':balance,'feature_set':fs,
            'extended':extended,'params':BASE_PARAMS[algorithm] | params}

def experiment_id(spec):
    encoded = json.dumps(spec, sort_keys=True, ensure_ascii=True).encode()
    return f"{spec['stage']}_{spec['algorithm']}_{hashlib.sha256(encoded).hexdigest()[:10]}"

class PipelineTransformer(TransformerMixin, BaseEstimator):
    """Bọc tiền xử lý sklearn để dùng như transformer trong imbalanced-learn."""
    def __init__(self, preprocessing):
        self.preprocessing = preprocessing

    def fit(self, X, y=None):
        self.preprocessing_ = clone(self.preprocessing).fit(X, y)
        return self

    def transform(self, X):
        return self.preprocessing_.transform(X)

    def get_feature_names_out(self, input_features=None):
        return self.preprocessing_.get_feature_names_out(input_features)

def make_pipeline(spec):
    algorithm = spec['algorithm']
    if algorithm=='dummy_classifier':
        pipeline = Pipeline([('preprocessing',build_preprocessor(scaler='none')),
                             ('classifier',DummyClassifier())])
    else:
        pipeline = build_experiment_pipeline(
            algorithm,feature_set=spec['feature_set'],balance=spec['balance'],bands=spec['extended'],
            quantitative_indicators=spec['extended'])
        if spec['balance']=='random_oversampling':
            pipeline.set_params(
                preprocessing=PipelineTransformer(pipeline.named_steps['preprocessing']),
                resampling__sampling_strategy=.5,
            )
    pipeline.set_params(**{f'classifier__{k}':v for k,v in spec['params'].items()})
    return pipeline

def metric_values(y, prob, threshold=.5):
    tn,fp,fn,tp = confusion_matrix(y, prob>=threshold, labels=[0,1]).ravel().tolist()
    precision = tp/(tp+fp) if tp+fp else 0.
    recall = tp/(tp+fn)
    specificity = tn/(tn+fp)
    return {'accuracy':(tp+tn)/(tp+tn+fp+fn),'balanced_accuracy':(recall+specificity)/2,
            'precision':precision,'recall':recall,'specificity':specificity,
            'f1':2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0.,
            'roc_auc':roc_auc_score(y,prob),'ap':average_precision_score(y,prob),
            'tp':tp,'tn':tn,'fp':fp,'fn':fn}

class TimedClassifier(ClassifierMixin, BaseEstimator):
    """Ghi thời gian fit của từng pipeline để GridSearchCV xuất theo fold."""
    def __init__(self, pipeline):
        self.pipeline = pipeline

    def fit(self, X, y):
        self.pipeline_ = clone(self.pipeline)
        start = perf_counter()
        with warnings.catch_warnings(record=True) as caught, threadpool_limits(limits=1):
            warnings.simplefilter('always',ConvergenceWarning)
            self.pipeline_.fit(X,y)
        self.fit_s_ = perf_counter()-start
        self.convergence_warnings_ = sum(issubclass(w.category,ConvergenceWarning) for w in caught)
        self.classes_ = self.pipeline_.classes_
        self.encoded_width_ = len(self.pipeline_.named_steps['preprocessing'].get_feature_names_out())
        self.training_rows_ = len(y)
        sampler = self.pipeline_.named_steps.get('resampling')
        self.resampled_rows_ = len(sampler.sample_indices_) if sampler is not None else len(y)
        return self

    def predict_proba(self, X):
        with threadpool_limits(limits=1):
            return self.pipeline_.predict_proba(X)

def fold_score(estimator,X,y):
    start = perf_counter()
    prob = estimator.predict_proba(X)[:,list(estimator.classes_).index(1)]
    elapsed = perf_counter()-start
    metrics = metric_values(y,prob)
    return metrics | {'predict_s':elapsed,'fit_s':estimator.fit_s_,
                      'scoring_s':perf_counter()-start,'encoded_width':estimator.encoded_width_,
                      'convergence_warnings':estimator.convergence_warnings_,
                      'fit_rows':estimator.training_rows_,'resampled_rows':estimator.resampled_rows_,
                      'evaluation_rows':len(y)}

def checkpoint(path, signature, run):
    """Lưu kết quả CV đã hoàn tất để có thể tiếp tục sau gián đoạn."""
    if path.exists():
        saved = json.loads(path.read_text(encoding='utf-8'))
        if saved['signature']==signature:
            print(f'Dùng lại {path.stem}',flush=True)
            return saved['result']
    result = run()
    temp = path.with_suffix('.tmp')
    dump_json({'signature':signature,'result':result},temp)
    temp.replace(path)
    return result

def cv_experiments(X,y,folds,cache,signature):
    cache.mkdir(parents=True,exist_ok=True)
    all_specs, all_folds = {}, {}
    search_rows, best_rows = [], []
    def register(spec, results):
        eid = experiment_id(spec)
        all_specs[eid] = spec
        all_folds[eid] = results
        return eid

    def summarize(spec, rows):
        eid = experiment_id(spec)
        result = {'experiment_id':eid,'algorithm':spec['algorithm'],'stage':spec['stage'],
                  'balance':spec['balance'],'feature_set':spec['feature_set'],'extended':spec['extended'],
                  'params':json.dumps(spec['params'],sort_keys=True)}
        for key in [*METRICS,'fit_s','predict_s','scoring_s','encoded_width']:
            values = np.array([r[key] for r in rows])
            result[f'mean_{key}'] = float(values.mean())
            result[f'std_{key}'] = float(values.std(ddof=0))
        result['convergence_warnings'] = sum(r['convergence_warnings'] for r in rows)
        return result

    def evaluate(spec):
        eid = experiment_id(spec)
        def run():
            print(f'CV {eid} · {spec["balance"]} · {spec["feature_set"]}',flush=True)
            rows = []
            for number,(i,j) in enumerate(folds,1):
                estimator = TimedClassifier(make_pipeline(spec)).fit(X.iloc[i],y.iloc[i])
                rows.append({'fold':number,**fold_score(estimator,X.iloc[j],y.iloc[j])})
            return rows
        return register(spec, checkpoint(cache / f'{eid}.json',signature,run))

    baseline_ids = {name:evaluate(specification(name,'baseline')) for name in ALGORITHMS}
    balance_ids = []
    for name in ('logistic_regression','decision_tree','random_forest'):
        balance_ids.append(evaluate(specification(name,'imbalance',balance='class_weight')))
    for name in ('logistic_regression','decision_tree'):
        balance_ids.append(evaluate(specification(name,'imbalance',balance='random_oversampling')))
    def best(ids):
        valid = [eid for eid in ids if not sum(r['convergence_warnings'] for r in all_folds[eid])]
        if not valid:
            raise ValueError('Các cấu hình đều có cảnh báo hội tụ.')
        return max(valid,key=lambda eid: (np.mean([r['ap'] for r in all_folds[eid]]),eid))

    grid_bests = {}
    for algo, grid in GRIDS.items():
        options = [eid for eid in [baseline_ids[algo],*balance_ids] if all_specs[eid]['algorithm']==algo]
        balance = all_specs[best(options)]['balance']
        def search():
            grids = grid if isinstance(grid,list) else [grid]
            searcher = GridSearchCV(
                TimedClassifier(make_pipeline(specification(algo,'tuning',balance=balance))),
                [{f'pipeline__classifier__{k}':v for k,v in item.items()} for item in grids],
                scoring=fold_score,cv=folds,refit=False,n_jobs=1,error_score='raise')
            print(f'GridSearchCV {algo}: {len(ParameterGrid(grid))} cấu hình, cân bằng={balance}',flush=True)
            start = perf_counter()
            searcher.fit(X,y)
            wall = perf_counter()-start
            results = searcher.cv_results_
            data = []
            fields = [name.removeprefix('split0_test_') for name in results if name.startswith('split0_test_')]
            for pos,params in enumerate(results['params']):
                raw = {key.rsplit('__',1)[1]:value for key,value in params.items()}
                candidate = specification(algo,'tuning',balance=balance,**raw)
                rows = [{'fold':i+1,**{key:float(results[f'split{i}_test_{key}'][pos]) for key in fields}}
                        for i in range(len(folds))]
                data.append({'spec':candidate,'folds':rows,'grid_rank_ap':int(results['rank_test_ap'][pos])})
            return {'wall_s':wall,'candidates':data,'grid':grid}

        payload = checkpoint(cache / f'grid_{algo}_{balance}.json',signature,search)
        ids = []
        for row in payload['candidates']:
            eid = register(row['spec'],row['folds'])
            ids.append(eid)
            search_rows.append(summarize(row['spec'],row['folds']) | {
                'grid_rank_ap':row['grid_rank_ap'],'search_total_wall_s':payload['wall_s']})
        eid = best(ids)
        grid_bests[algo] = eid
        best_rows.append({'algorithm':algo,'experiment_id':eid,'balance':balance,
                          'best_params':json.dumps({k:v for k,v in all_specs[eid]['params'].items()
                                                   if any(k in g for g in (grid if isinstance(grid,list) else [grid]))}),
                          'classifier_params':json.dumps(all_specs[eid]['params']),
                          'best_score':float(np.mean([r['ap'] for r in all_folds[eid]])),
                          'search_total_wall_s':payload['wall_s'],'search_space':json.dumps(grid)})

    # Giữ tham số và chiến lược lớp cố định khi so sánh bộ đặc trưng.
    reference = all_specs[grid_bests['logistic_regression']]
    feature_ids = {}
    for code in FEATURE_SETS:
        feature_ids[code] = (grid_bests['logistic_regression'] if code=='FS01' else
                             evaluate(reference | {'stage':'feature_set','feature_set':code}))
    extended_id = evaluate(reference | {'stage':'feature_engineering','extended':True})
    selected_ids = {algo:best([eid for eid,spec in all_specs.items() if spec['algorithm']==algo])
                    for algo in ALGORITHMS}

    fold_table = pd.DataFrame(
        {**row,'experiment_id':eid,'algorithm':all_specs[eid]['algorithm'],
         'stage':all_specs[eid]['stage'],'balance':all_specs[eid]['balance'],
         'feature_set':all_specs[eid]['feature_set'],'extended':all_specs[eid]['extended']}
        for eid, rows in all_folds.items() for row in rows
    )
    summary = pd.DataFrame(summarize(spec,all_folds[eid]) for eid,spec in all_specs.items())
    return {'specs':all_specs,'folds':fold_table,'summary':summary,'baseline_ids':baseline_ids,
            'balance_ids':balance_ids,'grid_bests':grid_bests,'selected_ids':selected_ids,
            'search':pd.DataFrame(search_rows),'best_params':pd.DataFrame(best_rows),
            'feature_ids':feature_ids,'extended_id':extended_id}

def fit_validation(cv,X,y,X_val,y_val):
    """Fit Training một lần cho từng ứng viên cần đánh giá Validation."""
    ids = dict.fromkeys([*cv['baseline_ids'].values(),*cv['grid_bests'].values(),*cv['selected_ids'].values()])
    rows = []
    models, scores = {}, {}
    for eid in ids:
        spec = cv['specs'][eid]
        print(f'Fit toàn Training: {eid}',flush=True)
        timed = TimedClassifier(make_pipeline(spec)).fit(X,y)
        if timed.convergence_warnings_:
            raise ValueError(f'Cảnh báo hội tụ khi fit toàn Training: {eid}')
        start = perf_counter()
        score = timed.predict_proba(X_val)[:,list(timed.classes_).index(1)]
        predict_s = perf_counter()-start
        if len(score)!=len(y_val) or not np.isfinite(score).all():
            raise ValueError(f'Dự đoán Validation không hợp lệ: {eid}')
        models[eid], scores[eid] = timed.pipeline_, score
        rows.append({'experiment_id':eid,'algorithm':spec['algorithm'],'stage':spec['stage'],
                     'balance':spec['balance'],'feature_set':spec['feature_set'],'extended':spec['extended'],
                     'base_features':len(FEATURE_SETS[spec['feature_set']]),
                     'encoded_width':timed.encoded_width_,'fit_s':timed.fit_s_,'predict_s':predict_s,
                     'validation_rows':len(y_val),'fit_rows':timed.training_rows_,
                     'resampled_rows':timed.resampled_rows_,'threshold':.5,**metric_values(y_val,score)})
    return pd.DataFrame(rows),models,scores

def threshold_tables(cv, scores, y):
    """Khóa ngưỡng F1 theo mọi điểm cắt quan sát trên Validation."""
    rows, best = [], []
    for algo,eid in cv['selected_ids'].items():
        prob = scores[eid]
        if algo=='dummy_classifier':
            best.append({'algorithm':algo,'experiment_id':eid,'threshold':.5,'selection':'Mặc định Dummy',
                         **metric_values(y,prob,.5)})
            continue
        precision,recall,threshold = precision_recall_curve(y,prob)
        num = 2*precision[:-1]*recall[:-1]
        den = precision[:-1]+recall[:-1]
        f1 = np.divide(num,den,out=np.zeros_like(num),where=den>0)
        candidates = np.flatnonzero(np.isclose(f1,f1.max(),rtol=0,atol=1e-12))
        selected = float(threshold[candidates[-1]])
        common = {'algorithm':algo,'experiment_id':eid}
        best.append(common | {'threshold':selected,'selection':'F1 tối đa; ưu tiên ngưỡng cao nếu hòa'}
                    | metric_values(y,prob,selected))
        sorted_scores = np.sort(prob)
        sorted_pos = np.sort(prob[np.asarray(y)==1])
        ts = sorted(set(np.linspace(0,1,101).tolist()+[.5,selected]))
        # Đếm trực tiếp trên xác suất đã sắp xếp, kể cả các điểm xác suất bằng nhau.
        for t in ts:
            tp = len(sorted_pos)-int(np.searchsorted(sorted_pos,t,side='left'))
            fp = len(prob)-int(np.searchsorted(sorted_scores,t,side='left'))-tp
            fn = len(sorted_pos)-tp
            tn = len(prob)-len(sorted_pos)-fp
            rows.append(common | {'threshold':t,'precision':tp/(tp+fp) if tp+fp else 0.,
                                  'recall':tp/(tp+fn),'specificity':tn/(tn+fp),
                                  'f1':2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0.,
                                  'tp':tp,'tn':tn,'fp':fp,'fn':fn,'default':t==.5,'selected':t==selected})
    return pd.DataFrame(rows),pd.DataFrame(best)

def environment():
    memory = None
    if platform.system()=='Windows':
        import ctypes
        kib = ctypes.c_ulonglong()
        if ctypes.windll.kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(kib)):
            memory = round(kib.value / 2**20,2)
    cpu = os.environ.get('PROCESSOR_IDENTIFIER',platform.processor())
    return {'python':platform.python_version(),'os':platform.platform(),'cpu':cpu,'installed_ram_gib':memory,
            'logical_cpus':os.cpu_count(),'library_versions':{k:__import__(k).__version__ for k in
             ('numpy','pandas','scipy','sklearn','imblearn','joblib')},
            'seed':SEED,'cv':{'n_splits':3,'shuffle':True,'random_state':SEED},
            'parallelism':{'search_n_jobs':1,'forest_n_jobs':FOREST_JOBS,'blas_threads':1}}

def fixed_folds(X,y):
    cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED)
    return list(cv.split(X,y))

def cv_signature(root, paths):
    payload = {p.relative_to(root).as_posix(): value for p,value in paths.items()}
    payload['src/model_training.py'] = sha256(root / 'src/model_training.py')
    payload['environment'] = environment()
    return hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
