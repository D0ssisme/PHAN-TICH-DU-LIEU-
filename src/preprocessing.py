
"""Tiền xử lý BRFSS 2024. Khởi tạo pipeline mới cho từng lần đánh giá."""

from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd
from imblearn.over_sampling import RandomOverSampler
from imblearn.pipeline import Pipeline as SamplingPipeline
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import MissingIndicator, SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    FunctionTransformer, OneHotEncoder, OrdinalEncoder, RobustScaler, StandardScaler,
)
from sklearn.tree import DecisionTreeClassifier

from .data_cleaning import CLEAN_FEATURES, KEY, SURVEY_FIELDS, TARGET_FIELDS

TARGET = 'Diabetes_binary'
PARTITIONS = ('Training', 'Validation', 'Testing')
SPLIT_DTYPES = {key: 'string' for key in KEY}
QUANTITATIVE = ('BMI', 'PHYSHLTH', 'MENTHLTH')
# Mã được sắp theo giá trị sau mã hóa. Nam=0 và Nữ=1 theo SEXVAR.
BINARY_CODES = {name: [2, 1] for name in (
    'CHCKDNY2', 'CVDINFR4', 'EXERANY2', 'SMOKE100', 'DRNKANY6', 'MEDCOST1'
)}
BINARY_CODES['_SEX'] = [1, 2]
ORDINAL_CODES = {
    'GENHLTH': list(range(1, 6)),    # Xuất sắc → kém.
    '_AGEG5YR': list(range(1, 14)),  # 18–24 → 80+.
    'EDUCA': list(range(1, 7)),      # Học vấn thấp → cao.
}
NOMINAL = ('INCOME3', 'PRIMINS2', 'CHECKUP1')
MISSING_CODE = -1
assert set(CLEAN_FEATURES) == set(QUANTITATIVE) | BINARY_CODES.keys() | ORDINAL_CODES.keys() | set(NOMINAL)

MEDICAL = {'CHCKDNY2', 'CVDINFR4'}
ACCESS = {'PRIMINS2', 'MEDCOST1', 'CHECKUP1'}
FEATURE_SETS = {
    code: tuple(name for name in CLEAN_FEATURES if name not in excluded)
    for code, excluded in {'FS01': set(), 'FS02': MEDICAL, 'FS03': ACCESS, 'FS04': MEDICAL | ACCESS}.items()
}
DERIVED_GROUPS = {'BMI_band': 'BMI', 'PHYSHLTH_band': 'PHYSHLTH', 'MENTHLTH_band': 'MENTHLTH'}
MODEL_OPTIONS = {
    'logistic_regression': (LogisticRegression, 'standard', False),
    'decision_tree': (DecisionTreeClassifier, 'none', False),
    'random_forest': (RandomForestClassifier, 'none', False),
    'gaussian_nb': (GaussianNB, 'none', True),
}

def sha256(path: Path) -> str:
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()

def load_fixed_partitions(root: Path):
    """Đọc và ghép phân hoạch đã khóa theo đúng hai cột kiểu chuỗi."""
    interim = root / 'data/interim'
    source = interim / 'brfss_2024_cleaned.csv'
    split_path = interim / 'split_assignments.csv'
    config = json.loads((interim / 'split_config.json').read_text(encoding='utf-8'))
    if (config['key'] != KEY or config['stratify_by'] != TARGET or config['random_state'] != 42
        or config['ratios'] != dict(zip(PARTITIONS, [.70, .15, .15]))):
        raise ValueError('Cấu hình phân hoạch khác Giai đoạn 5.')
    if sha256(source) != config['source_sha256'] or sha256(split_path) != config['assignments_sha256']:
        raise ValueError('SHA-256 của dữ liệu hoặc phân hoạch khác cấu hình đã khóa.')

    data = pd.read_csv(source, dtype={**SPLIT_DTYPES, TARGET: 'int8'}, float_precision='round_trip')
    assignments = pd.read_csv(split_path, dtype=SPLIT_DTYPES)
    if assignments.columns.tolist() != [*KEY, 'split'] or len(assignments) != len(data):
        raise ValueError('Danh sách phân hoạch có cấu trúc hoặc kích thước sai.')
    if data[KEY].isna().any().any() or assignments.isna().any().any():
        raise ValueError('Khóa hoặc tập phân hoạch bị thiếu.')
    if not data['SEQNO'].str.fullmatch('[0-9]{10}').all():
        raise ValueError('SEQNO phải giữ đủ 10 chữ số.')
    if set(assignments['split']) != set(PARTITIONS):
        raise ValueError('Danh sách phân hoạch chứa tên tập không hợp lệ.')
    if not data['DIABETE4'].map({1: 1, 3: 0}).eq(data[TARGET]).all():
        raise ValueError('Diabetes_binary không khớp DIABETE4.')

    joined = data.merge(assignments, on=KEY, how='left', validate='one_to_one')
    if joined['split'].isna().any():
        raise ValueError('Có khóa không khớp với phân hoạch cố định.')
    result = {}
    for name in PARTITIONS:
        part = joined.loc[joined['split'].eq(name)].reset_index(drop=True)
        # Mỗi bộ có cùng chỉ mục số dòng. Metadata giữ tên khóa gốc.
        result[name] = (part[CLEAN_FEATURES], part[TARGET],
                        part[[*SURVEY_FIELDS, TARGET_FIELDS[0]]])
    return result, config

def add_bands(frame):
    """Bản mở rộng thử nghiệm, thêm nhóm và giữ nguyên cột số."""
    result = frame.copy()
    # Codebook _BMI5CAT có mã trống ở 99,99. Các mốc dưới lấy từ Codebook.
    result['BMI_band'] = pd.cut(frame['BMI'].where(frame['BMI'].lt(99.99)),
                                [-np.inf, 18.5, 25, 30, 99.99],
                                labels=False, right=False).astype(float)
    for band, raw in [('PHYSHLTH_band', 'PHYSHLTH'), ('MENTHLTH_band', 'MENTHLTH')]:
        result[band] = pd.cut(frame[raw], [-1, 0, 7, 14, 30], labels=False).astype(float)
    return result

def band_names(transformer, input_features):
    return np.asarray([*input_features, *DERIVED_GROUPS], dtype=object)

def encode_binary(values, names):
    """Ánh xạ từng mã hợp lệ thành 0/1, giữ -1 cho mã chưa biết."""
    result = np.full(values.shape, -1.0)
    for idx, name in enumerate(names):
        for encoded, raw in enumerate(BINARY_CODES[name]):
            result[values[:, idx] == raw, idx] = encoded
    return result

def build_preprocessor(feature_set='FS01', scaler='standard', *, dense=False,
                       ordinal_scaling=False, quantitative_indicators=False, bands=False):
    """Tạo pipeline chưa fit; mọi thống kê sẽ được học trên dữ liệu fit."""
    columns = FEATURE_SETS[feature_set]
    scalers = {'none': 'passthrough', 'standard': StandardScaler(), 'robust': RobustScaler()}
    numeric = Pipeline([('imputer', SimpleImputer(strategy='median')), ('scaler', scalers[scaler])])
    binary_names = [name for name in columns if name in BINARY_CODES]
    ordinal_names = [name for name in columns if name in ORDINAL_CODES]
    nominal_names = [name for name in columns if name in NOMINAL]
    nominal_names += list(DERIVED_GROUPS) if bands else []

    # Mode giữ mã trong thang hợp lệ. Chỉ báo riêng bảo toàn thông tin thiếu.
    def encode_ordered(names, codes, scale=False):
        steps = [
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('encoder', OrdinalEncoder(categories=[codes[name] for name in names],
                                       handle_unknown='use_encoded_value', unknown_value=-1)),
        ]
        if scale:
            steps.append(('scaler', StandardScaler()))
        return Pipeline(steps)

    nominal = Pipeline([
        ('imputer', SimpleImputer(strategy='constant', fill_value=MISSING_CODE)),
        ('encoder', OneHotEncoder(handle_unknown='ignore', sparse_output=not dense)),
    ])
    indicator_names = binary_names + ordinal_names
    if quantitative_indicators:
        indicator_names += list(QUANTITATIVE)
    columns_transform = ColumnTransformer([
        ('numeric', numeric, list(QUANTITATIVE)),
        ('binary', Pipeline([
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('encoder', FunctionTransformer(encode_binary, kw_args={'names': binary_names},
                                            feature_names_out='one-to-one')),
        ]), binary_names),
        ('ordinal', encode_ordered(ordinal_names, ORDINAL_CODES, ordinal_scaling), ordinal_names),
        ('nominal', nominal, nominal_names),
        ('missing', MissingIndicator(features='all', error_on_new=False), indicator_names),
    ], verbose_feature_names_out=False, sparse_threshold=0 if dense else 1.0)

    steps = []
    if bands:
        steps.append(('bands', FunctionTransformer(add_bands, feature_names_out=band_names)))
    steps.append(('columns', columns_transform))
    return Pipeline(steps)

def build_experiment_pipeline(algorithm, feature_set='FS01', balance='original', **options):
    """Ghép cấu hình chưa fit cho Giai đoạn 7; sampler chỉ chạy trong fit."""
    estimator, scaler, dense = MODEL_OPTIONS[algorithm]
    if balance not in {'original', 'class_weight', 'random_oversampling'}:
        raise ValueError('SMOTENC đang ở mức thiết kế và chưa có pipeline thực thi.')
    arguments = {} if algorithm == 'gaussian_nb' else {'random_state': 42}
    if balance == 'class_weight':
        if estimator is GaussianNB:
            raise ValueError('GaussianNB không có tham số class_weight.')
        arguments['class_weight'] = 'balanced'
    prep = build_preprocessor(feature_set, **({'scaler': scaler, 'dense': dense} | options))
    steps = [('preprocessing', prep)]
    if balance == 'random_oversampling':
        steps.append(('resampling', RandomOverSampler(random_state=42)))
        return SamplingPipeline([*steps, ('classifier', estimator(**arguments))])
    return Pipeline([*steps, ('classifier', estimator(**arguments))])
