
"""Đánh giá pipeline đã khóa. Module chỉ gọi transform và predict_proba."""

from pathlib import Path
from time import perf_counter
import json

import joblib
import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.inspection import permutation_importance
from sklearn.metrics import (
    accuracy_score, average_precision_score, balanced_accuracy_score, brier_score_loss,
    confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score,
)
from sklearn.model_selection import train_test_split
from threadpoolctl import threadpool_limits

from .model_training import ALGORITHMS, METRICS, SEED, metric_values, verify_inputs
from .preprocessing import CLEAN_FEATURES, FEATURE_SETS, KEY, TARGET, sha256

ERRORS = ('TP','TN','FP','FN')
QUANT = ('BMI','PHYSHLTH','MENTHLTH')
SMALL_GROUP = 50
SMALL_CLASS = 20
BMI_EDGES = [-np.inf,18.5,25,30,99.99,np.inf]
BMI_LABELS = ['<18,5','18,5–<25','25–<30','30–<99,99','99,99 theo Codebook']
AGE_LABELS = ['18–24',*[f'{i}–{i+4}' for i in range(25,80,5)],'80+']
HEALTH_LABELS = dict(enumerate(['Xuất sắc','Rất tốt','Tốt','Khá','Kém'],1))

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def check(checks, name, condition, detail):
    if not condition:
        raise ValueError(f'{name}: {detail}')
    checks.append({'check':name,'passed':True,'detail':detail})

def load_evaluation(root):
    """Xác minh dữ liệu, các khóa, và 5 pipeline theo cấu hình Giai đoạn 7."""
    datasets, sizes, checks, hashes = verify_inputs(root)
    trained = root / 'models/trained'
    stage7 = root / 'results/tables/06_model_training'
    prior_integrity = pd.read_csv(stage7 / 'input_integrity.csv')
    check(checks,'SHA-256 lịch sử Giai đoạn 7',
          all(sha256(root / row.file)==row.sha256_after for row in prior_integrity.itertuples()),
          f'{len(prior_integrity)} tệp')
    paths = [root / 'notebooks/06_model_training.ipynb',root / 'src/model_training.py',
             root / 'docs/model_training_summary.md',root / 'docs/eda_summary.md',
             root / 'docs/preprocessing_summary.md',root / 'docs/data_dictionary.md']
    paths += list(stage7.glob('*.csv'))
    paths += list((root / 'results/figures/06_model_training').glob('*.png'))
    paths += list(trained.glob('*.json')) + [trained / f'{a}.joblib' for a in ALGORITHMS]
    hashes.update({p:sha256(p) for p in paths})
    prior_cv = pd.read_csv(stage7 / 'cross_validation_summary.csv')
    prior_folds = pd.read_csv(stage7 / 'cross_validation_fold_results.csv')
    prior_checks = pd.read_csv(stage7 / 'data_leakage_checks.csv')
    check(checks,'Giai đoạn 7 hoàn tất',len(prior_cv)==30 and len(prior_folds)==90
          and len(prior_checks)==25 and prior_checks['passed'].all(),'30 cấu hình, 90 fold và 25 mục đạt')
    selected = read_json(trained / 'selected_model.json')
    specs = read_json(trained / 'model_configurations.json')
    best = read_json(trained / 'best_hyperparameters.json')
    thresholds = pd.DataFrame(read_json(trained / 'selected_thresholds.json')).set_index('algorithm')
    comparison = pd.read_csv(stage7 / 'validation_model_comparison.csv',float_precision='round_trip')
    finalists = comparison.loc[comparison['algorithm_finalist']].set_index('algorithm')
    check(checks,'Đủ cấu hình và ngưỡng',set(finalists.index)==set(thresholds.index)==set(ALGORITHMS)
          and len(specs)==30 and len(best)==4 and thresholds['threshold'].between(0,1).all()
          and thresholds['experiment_id'].equals(finalists['experiment_id'].reindex(thresholds.index)),
          'Tất cả pipeline khớp ID thực nghiệm của Validation')
    cfg = read_json(root / 'data/processed/preprocessing_config.json')
    file = cfg['files']['Testing']['dataset']
    data = pd.read_csv(root / 'data/processed' / file,dtype={TARGET:'int8'},float_precision='round_trip')
    y = data.pop(TARGET)
    metadata = pd.read_csv(root / 'data/processed' / cfg['files']['Testing']['metadata'],dtype=cfg['key_dtypes'])
    check(checks,'Dữ liệu Testing và metadata căn hàng',data.shape==(66291,16)
          and data.columns.tolist()==CLEAN_FEATURES and y.value_counts().to_dict()=={0:56419,1:9872}
          and metadata['row_index'].equals(pd.Series(np.arange(len(y)),name='row_index'))
          and metadata['DIABETE4'].map({1:1,3:0}).eq(y).all(),'Kiểm tra nhãn, thứ tự và 16 cột')
    models = {}
    for algo in ALGORITHMS:
        models[algo] = joblib.load(trained / f'{algo}.joblib')
        model = models[algo]
        spec = specs[thresholds.at[algo,'experiment_id']]
        classifier = model.named_steps['classifier']
        preprocessor = model.named_steps['preprocessing']
        encoded = preprocessor.get_feature_names_out().tolist()
        known = FEATURE_SETS[spec['feature_set']]
        sampling_ok = ('resampling' in model.named_steps)==(spec['balance']=='random_oversampling')
        weight_ok = classifier.get_params().get('class_weight')==(
            'balanced' if spec['balance']=='class_weight' else None)
        lineage_ok = all(any(c==name or name.startswith(c+'_')
                             for c in known)
                         for name in (c.removeprefix('missingindicator_') for c in encoded))
        check(checks,f'Pipeline khóa {algo}',spec['algorithm']==algo and list(model.classes_)==[0,1]
              and all(classifier.get_params()[k]==v for k,v in spec['params'].items())
              and sampling_ok and weight_ok and lineage_ok and len(encoded)==finalists.at[algo,'encoded_width'],
              'Kiểu lớp, tham số, cân bằng, chiều và ánh xạ đặc trưng')
    rf = models['random_forest']
    check(checks,'Random Forest và ngưỡng khớp JSON',selected['algorithm']=='random_forest'
          and selected['feature_set']=='FS01' and selected['balance']=='original'
          and selected['base_features']==CLEAN_FEATURES
          and selected['threshold']==thresholds.at['random_forest','threshold']
          and selected['experiment_id']==thresholds.at['random_forest','experiment_id']
          and selected['pipeline']=='models/trained/random_forest.joblib'
          and sha256(root / selected['pipeline'])==selected['pipeline_sha256']
          and rf.named_steps['preprocessing'].get_feature_names_out().tolist()==selected['encoded_features']
          and list(selected['feature_lineage'])==selected['encoded_features']
          and set(selected['feature_lineage'].values())==set(CLEAN_FEATURES)
          and abs(selected['validation_at_0_5']['ap']-finalists.at['random_forest','ap'])<1e-12,
          f'Ngưỡng chính xác {selected["threshold"]!r}')
    return {'training':datasets['Training'][0],'X':data,'y':y,'metadata':metadata,'models':models,
            'locked':selected,'thresholds':thresholds,'checks':checks,'hashes':hashes,'stage7':stage7,
            'finalists':finalists,'sizes':sizes}

def score(model, frame):
    with threadpool_limits(limits=1):
        return model.predict_proba(frame)[:,list(model.classes_).index(1)]

def evaluate_models(bundle):
    X,y = bundle['X'],bundle['y']
    rows, matrices, probabilities, elapsed = [],[],{},{}
    for algo,model in bundle['models'].items():
        start = perf_counter()
        prob = score(model,X)
        elapsed[algo] = perf_counter()-start
        assert len(prob)==len(y) and np.isfinite(prob).all() and np.logical_and(prob>=0,prob<=1).all()
        probabilities[algo] = prob
        protocols = [('default',.5)]
        if algo!='dummy_classifier':
            protocols.append(('locked',float(bundle['thresholds'].at[algo,'threshold'])))
        for protocol,threshold in protocols:
            predicted = prob>=threshold
            metrics = metric_values(y,prob,threshold)
            raw = confusion_matrix(y,predicted,labels=[0,1])
            assert raw.sum()==len(y)
            independent = [
                accuracy_score(y,predicted),balanced_accuracy_score(y,predicted),
                precision_score(y,predicted,zero_division=0),recall_score(y,predicted),
                accuracy_score(y[y.eq(0)],predicted[y.eq(0)]),f1_score(y,predicted,zero_division=0),
                roc_auc_score(y,prob),average_precision_score(y,prob),
            ]
            assert np.allclose(independent,[metrics[m] for m in METRICS])
            rows.append({'algorithm':algo,'protocol':protocol,'threshold':threshold,'rows':len(y),**metrics})
            for actual in (0,1):
                for pred in (0,1):
                    count = int(raw[actual,pred])
                    matrices.append({'algorithm':algo,'protocol':protocol,'threshold':threshold,
                                     'actual':actual,'predicted':pred,'count':count,
                                     'pct_within_actual':100*count/raw[actual].sum()})
    return pd.DataFrame(rows),pd.DataFrame(matrices),probabilities,elapsed

def stratified_rows(y, size):
    rows,_ = train_test_split(np.arange(len(y)),train_size=size,stratify=y,random_state=SEED)
    return np.sort(rows)

def bootstrap(y,prob,threshold,repeats=500):
    """Bootstrap i.i.d. theo bản ghi, ngưỡng cố định trong mọi lần lặp."""
    y = np.asarray(y)
    prediction = prob>=threshold
    rng = np.random.default_rng(SEED)
    samples = []
    for _ in range(repeats):
        idx = rng.integers(len(y),size=len(y))
        samples.append([average_precision_score(y[idx],prob[idx]),roc_auc_score(y[idx],prob[idx]),
                        f1_score(y[idx],prediction[idx],zero_division=0)])
    low,high = np.percentile(samples,[2.5,97.5],axis=0)
    metrics = metric_values(y,prob,threshold)
    return pd.DataFrame({'metric':['ap','roc_auc','f1'],'estimate':[metrics[k] for k in ('ap','roc_auc','f1')],
                         'lower_95':low,'upper_95':high,'repeats':repeats,'n':len(y),
                         'method':'Bootstrap percentile i.i.d., không trọng số','seed':SEED,'threshold':threshold})

def calibration(y,probabilities):
    rows,bins = [],[]
    for algo,prob in probabilities.items():
        global_mean = float(np.mean(prob))
        baseline = float(y.mean())
        rows.append({'algorithm':algo,'brier':brier_score_loss(y,prob),
                     'brier_constant_test_prevalence_reference':baseline*(1-baseline),
                     'mean_score':global_mean,'observed_prevalence':baseline,'n':len(y)})
        grouped = pd.DataFrame({'score':prob,'label':y,
                                'bin':np.minimum((prob*10).astype(int),9)}).groupby('bin')
        for group,part in grouped:
            bins.append({'algorithm':algo,'bin':int(group),'n':len(part),
                         'mean_score':part.score.mean(),'positive_rate':part.label.mean()})
    return pd.DataFrame(rows),pd.DataFrame(bins)

def bmi_group(values):
    return pd.cut(values,BMI_EDGES,labels=BMI_LABELS,right=False).astype('string').fillna('Thiếu')

def error_labels(y, predicted):
    return np.select([y.eq(1)&predicted,y.eq(0)&~predicted,y.eq(0)&predicted],['TP','TN','FP'],default='FN')

def error_analysis(X,y,prob,threshold,book,case_ids):
    pred = prob>=threshold
    errors = pd.Series(error_labels(y,pred),name='error_group',index=X.index)
    missing = X.isna().sum(axis=1)
    summary, details = [],[]
    for group in ERRORS:
        block = X.loc[errors.eq(group)]
        summary.append({'error_group':group,'n':len(block),'pct_test':100*len(block)/len(X),
                        'score_mean':prob[block.index].mean(),'score_median':np.median(prob[block.index]),
                        'mean_missing_count':missing.loc[block.index].mean()})
        for name,values in block.items():
            n_valid = int(values.count())
            base = {'error_group':group,'variable':name,'n_group':len(block),'n_valid':n_valid,
                    'n_missing':len(block)-n_valid}
            if name in QUANT:
                details.append(base | {'type':'Định lượng','mean':values.mean(),'median':values.median(),
                                       'std':values.std(),'min':values.min(),'max':values.max(),
                                       'q1':values.quantile(.25),'q3':values.quantile(.75)})
            else:
                observed = values.value_counts()
                for k in sorted(X[name].dropna().unique()):
                    n = int(observed.get(k,0))
                    details.append(base | {'type':'Phân loại','raw_code':int(k),
                                           'level':book[name]['codes'][str(int(k))],'count':n,
                                           'pct_group':100*n/len(block),'pct_observed':100*n/n_valid})
                details.append(base | {'type':'Phân loại','raw_code':'BLANK','level':'Thiếu',
                                       'count':len(block)-n_valid,'pct_group':100*(len(block)-n_valid)/len(block)})
    # Hai biến bệnh đồng mắc chỉ được đếm khi có đủ hai câu trả lời.
    conditions = X[['CHCKDNY2','CVDINFR4']]
    comorbidity = conditions.eq(1).sum(axis=1).map({0:'Không ghi nhận',1:'Một bệnh',2:'Hai bệnh'})
    strata = {
        '_AGEG5YR':X['_AGEG5YR'].map(dict(enumerate(AGE_LABELS,1))),
        '_SEX':X['_SEX'].map({1:'Nam',2:'Nữ'}),
        'BMI':bmi_group(X.BMI),
        'GENHLTH':X.GENHLTH.map(HEALTH_LABELS),
        'comorbidity':comorbidity.mask(conditions.isna().any(axis=1)),
        'missingness':pd.cut(missing,[-1,0,2,16],labels=['Đủ 16 biến','Thiếu 1–2 biến','Thiếu ≥3 biến']),
        'INCOME3':X['INCOME3'].map({i:('Dưới 35 nghìn USD' if i<=5 else
                                     '35–dưới 75 nghìn USD' if i<=7 else 'Từ 75 nghìn USD')
                                  for i in range(1,12)}),
    }
    rows=[]
    def ratio(a,b): return a/b if b else np.nan
    for name,groups in strata.items():
        for level,idx in groups.astype('string').fillna('Thiếu').groupby(
                groups.astype('string').fillna('Thiếu'),sort=False).groups.items():
            tn,fp,fn,tp = confusion_matrix(y.loc[idx],pred[idx],labels=[0,1]).ravel().tolist()
            n0,n1 = tn+fp,tp+fn
            small=len(idx)<SMALL_GROUP or min(n0,n1)<SMALL_CLASS
            rows.append({'variable':name,'group':level,'n':len(idx),'label_0':n0,'label_1':n1,
                         'predicted_positive':tp+fp,'precision':ratio(tp,tp+fp),
                         'recall':ratio(tp,n1),'f1':ratio(2*tp,2*tp+fp+fn),
                         'fpr':ratio(fp,n0),'fnr':ratio(fn,n1),'tp':tp,'tn':tn,'fp':fp,'fn':fn,
                         'small_group_or_class':small,'one_actual_class':not (n0 and n1),
                         'undefined_metrics':'; '.join(name for name,den in
                             [('precision',tp+fp),('recall',n1),('f1',2*tp+fp+fn),('fpr',n0),('fnr',n1)] if not den)})
    subgroups=pd.DataFrame(rows)
    assert subgroups.groupby('variable').n.sum().eq(len(X)).all()
    examples=[]
    def add(i,reason,notes):
        examples.append({'case_id':case_ids[i],'error_group':errors.iat[i],'selection':reason,
                         'score':prob[i],'cutoff_distance':abs(prob[i]-threshold),
                         'label':int(y.iat[i]),'prediction':int(pred[i]),'missing_features':int(missing.iat[i]),
                         'BMI_group':bmi_group(X.BMI.iloc[[i]]).iat[0],
                         'age_group':strata['_AGEG5YR'].iloc[i],
                         'general_health':strata['GENHLTH'].iloc[i],'interpretation_limit':notes})
    for group in ('FP','FN'):
        idx=np.flatnonzero(errors.eq(group))
        confidence=prob[idx] if group=='FP' else 1-prob[idx]
        add(idx[np.argmax(confidence)],'Điểm bất đồng mạnh với nhãn',
            'Lỗi so với tự báo cáo; nguyên nhân thực tế chưa xác định.')
        add(idx[np.argmin(abs(prob[idx]-threshold))],'Gần ngưỡng',
            'Sai khác nhỏ về điểm hoặc ngưỡng có thể đảo nhãn dự đoán.')
        add(idx[np.argmax(missing.iloc[idx].to_numpy())],'Nhiều ô thiếu',
            'Mô hình dùng giá trị điền hoặc chỉ báo; tác động riêng của thiếu chưa xác định.')
    patterns=pd.util.hash_pandas_object(X,index=False)
    pair_found=False
    for wrong,right in [('FP','TP'),('FN','TN')]:
        candidates=patterns[errors.eq(wrong)]
        matches=patterns[errors.eq(right)]
        shared=candidates.loc[candidates.isin(matches)]
        if not shared.empty:
            i=int(shared.index[0])
            for j in matches.index[matches.eq(patterns.iat[i])]:
                if np.array_equal(X.iloc[i].to_numpy(),X.iloc[j].to_numpy(),equal_nan=True):
                    add(i,'Cặp khác nhãn, cùng bộ 16 biến','Hai dòng có bộ giá trị và mẫu thiếu giống nhau.')
                    add(j,'Cặp khác nhãn, cùng bộ 16 biến','Nhãn tự báo cáo khác nhau; điểm mô hình giống nhau.')
                    pair_found=True
                    break
        if pair_found:
            break
    return errors,pd.DataFrame(summary),pd.DataFrame(details),subgroups,pd.DataFrame(examples),pair_found

def what_if(model,training,threshold):
    """Mốc A từ hồ sơ Training hoàn chỉnh, thay đổi theo tổ hợp có hỗ trợ."""
    eligible=training.dropna()
    base_pool=eligible.loc[eligible['_AGEG5YR'].eq(6)&eligible['PRIMINS2'].eq(1)
                           &eligible['EXERANY2'].eq(1)&eligible['GENHLTH'].eq(3)
                           &eligible['CHCKDNY2'].eq(2)&eligible['CVDINFR4'].eq(2)]
    base=base_pool.loc[base_pool['BMI'].sub(28).abs().idxmin()]
    cases={
        'BMI': [{'BMI':v} for v in (22.,25.,30.,35.,40.)],
        'Nhóm tuổi':[{'_AGEG5YR':v} for v in (2,4,8,10,12)],
        'Vận động':[{'EXERANY2':v} for v in (1,2)],
        'Sức khỏe tổng quát':[{'GENHLTH':v} for v in (1,2,3,4,5)],
        'Kết hợp':[
            {'BMI':23.,'_AGEG5YR':3,'EXERANY2':1,'GENHLTH':2},
            {'BMI':28.,'_AGEG5YR':6,'EXERANY2':1,'GENHLTH':3},
            {'BMI':35.,'_AGEG5YR':11,'EXERANY2':2,'GENHLTH':4},
            {'BMI':38.,'_AGEG5YR':10,'EXERANY2':2,'GENHLTH':5},
        ],
    }
    values,rows=[base.copy()],[]
    for scenario,changes in cases.items():
        for changed in changes:
            row=base.copy()
            for name,value in changed.items():
                row[name]=value
                if name=='BMI':
                    assert 18.5<=value<=45
                else:
                    assert training[name].eq(value).any()
            # Hỗ trợ chung trên các trường thay đổi và nhóm bảo hiểm của hồ sơ.
            support=eligible['PRIMINS2'].eq(row['PRIMINS2'])
            for field in ['_AGEG5YR','GENHLTH','EXERANY2']:
                support &= eligible[field].eq(row[field])
            support &= eligible['BMI'].sub(row.BMI).abs().le(2)
            count=int(support.sum())
            if count==0:
                raise ValueError(f'Hồ sơ giả định thiếu hỗ trợ lân cận trong Training: {changed}')
            rows.append({'scenario':scenario,'hypothetical':True,'profile':f'W{len(rows)+1:02}',
                         'changed_core_values_before':json.dumps({k:float(base[k]) for k in changed}),
                         'changed_core_values_after':json.dumps(changed),'support_training':count,
                         **{name:float(row[name]) for name in CLEAN_FEATURES}})
            values.append(row)
    frame=pd.DataFrame(values,columns=CLEAN_FEATURES)
    prob=score(model,frame)
    result=pd.DataFrame(rows)
    result['base_score']=prob[0]
    result['score']=prob[1:]
    result['delta_score']=prob[1:]-prob[0]
    result['base_predicted']=int(prob[0]>=threshold)
    result['predicted']=(prob[1:]>=threshold).astype(int)
    result['threshold']=threshold
    return result

def importance(model,X,y,lineage):
    names=model.named_steps['preprocessing'].get_feature_names_out().tolist()
    assert names==list(lineage)
    mdi=pd.DataFrame({'encoded_feature':names,'variable':[lineage[name] for name in names],
                      'importance':model.named_steps['classifier'].feature_importances_})
    assert np.isclose(mdi.importance.sum(),1)
    grouped=mdi.groupby('variable',as_index=False).importance.sum().sort_values('importance',ascending=False)
    idx=stratified_rows(y,5000)
    with threadpool_limits(limits=1):
        estimated=permutation_importance(model,X.iloc[idx],y.iloc[idx],scoring='average_precision',
                                        n_repeats=5,random_state=SEED,n_jobs=1)
    permutation=pd.DataFrame({'variable':X.columns,'mean_ap_loss':estimated.importances_mean,
                              'std_ap_loss':estimated.importances_std,
                              'baseline_sample_ap':average_precision_score(y.iloc[idx],score(model,X.iloc[idx])),
                              'n':len(idx),'repeats':5,'seed':SEED}).sort_values('mean_ap_loss',ascending=False)
    return mdi,grouped,permutation

def explain_rf(model,X,y,errors,prob,threshold,lineage):
    import shap
    names=list(lineage)
    before=model.named_steps['preprocessing']
    forest=model.named_steps['classifier']
    assert before.get_feature_names_out().tolist()==names
    y_index=list(forest.classes_).index(1)
    sample_idx=stratified_rows(y,1000)
    local_indices=[]
    for group in ERRORS:
        candidates=np.flatnonzero(errors.eq(group))
        local_indices.append(candidates[np.argmin(abs(prob[candidates]-threshold))])
    idx=np.concatenate([sample_idx,local_indices])

    def dense(values):
        return values.toarray() if sparse.issparse(values) else values
    z=dense(before.transform(X.iloc[idx]))

    explainer=shap.TreeExplainer(forest,feature_perturbation='tree_path_dependent',model_output='raw',feature_names=names)
    explanation=explainer(z)
    assert explanation.shape==(len(idx),len(names),2) and list(explanation.feature_names)==names
    values=explanation.values[:,:,y_index]
    bases=explanation.base_values[:,y_index]
    residual=np.abs(bases+values.sum(axis=1)-prob[idx])
    assert residual.max()<1e-4
    global_values=values[:len(sample_idx)]
    grouped=np.column_stack([values[:,[lineage[k]==name for k in names]].sum(axis=1) for name in CLEAN_FEATURES])
    assert np.allclose(grouped.sum(axis=1),values.sum(axis=1))
    encoded=pd.DataFrame({'encoded_feature':names,'variable':[lineage[k] for k in names],
                          'mean_abs_shap':np.abs(global_values).mean(axis=0),
                          'mean_signed_shap':global_values.mean(axis=0)})
    grouped_table=pd.DataFrame({'variable':CLEAN_FEATURES,
                                'mean_abs_grouped_shap':np.abs(grouped[:len(sample_idx)]).mean(axis=0),
                                'mean_signed_grouped_shap':grouped[:len(sample_idx)].mean(axis=0)})
    details={'shap_version':shap.__version__,'seed':SEED,'global_n':len(sample_idx),'background':'Tần suất nhánh và lá từ Training đã lưu trong cây; không lấy thêm bản ghi',
             'max_abs_additivity_residual':float(residual.max()),'output':'predict_proba lớp 1',
             'method':'TreeExplainer tree_path_dependent','class_index':y_index,'shape':list(explanation.shape)}
    return encoded,grouped_table,explanation[:,:,y_index],sample_idx,local_indices,details


