"""Đọc kết quả đã công bố và gọi pipeline Random Forest đã khóa."""

import hashlib
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / 'results/tables'
EDA = '04_eda'
EVALUATION = '07_model_evaluation'
METRICS = ROOT / 'results/metrics' / EVALUATION / 'selected_test_metrics.json'
MODEL_DIR = ROOT / 'models/trained'

FEATURE_NAMES = {
    'BMI': 'BMI (kg/m²)', 'GENHLTH': 'Sức khỏe tổng quát',
    'PHYSHLTH': 'Số ngày sức khỏe thể chất kém', 'MENTHLTH': 'Số ngày sức khỏe tinh thần kém',
    'CHCKDNY2': 'Tiền sử bệnh thận', 'CVDINFR4': 'Tiền sử nhồi máu cơ tim',
    'EXERANY2': 'Vận động ngoài công việc', 'SMOKE100': 'Đã hút ít nhất 100 điếu thuốc',
    'DRNKANY6': 'Uống đồ có cồn gần đây', '_AGEG5YR': 'Nhóm tuổi', '_SEX': 'Giới tính ghi nhận',
    'EDUCA': 'Trình độ học vấn', 'INCOME3': 'Thu nhập hộ gia đình',
    'PRIMINS2': 'Nguồn bảo hiểm y tế chính', 'MEDCOST1': 'Rào cản chi phí khám',
    'CHECKUP1': 'Lần khám định kỳ gần nhất',
}
MODEL_NAMES = {
    'dummy_classifier': 'DummyClassifier', 'logistic_regression': 'Logistic Regression',
    'decision_tree': 'Decision Tree', 'random_forest': 'Random Forest',
    'gaussian_nb': 'Gaussian Naive Bayes',
}
FEATURES = tuple(FEATURE_NAMES)
QUANTITATIVE = {'BMI': (0.01, 99.99, 0.1), 'PHYSHLTH': (0, 30, 1), 'MENTHLTH': (0, 30, 1)}
GROUPS = {
    'Sức khỏe': ('BMI', 'GENHLTH', 'PHYSHLTH', 'MENTHLTH'),
    'Tiền sử và lối sống': ('CHCKDNY2', 'CVDINFR4', 'EXERANY2', 'SMOKE100', 'DRNKANY6'),
    'Thông tin nhân khẩu': ('_AGEG5YR', '_SEX', 'EDUCA', 'INCOME3'),
    'Tiếp cận y tế': ('PRIMINS2', 'MEDCOST1', 'CHECKUP1'),
}

@st.cache_data(show_spinner=False)
def read_csv(path: Path, modified_ns: int) -> pd.DataFrame:
    return pd.read_csv(path)

@st.cache_data(show_spinner=False)
def read_json(path: Path, modified_ns: int) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))

def table(stage, name):
    path = TABLES / stage / f'{name}.csv'
    return read_csv(path, path.stat().st_mtime_ns)

def test_metrics():
    return read_json(METRICS, METRICS.stat().st_mtime_ns)

@st.cache_resource(show_spinner=False)
def load_locked_model(config_path: Path, config_ns: int, path: Path, model_ns: int):
    config = read_json(config_path, config_ns)
    with path.open('rb') as file:
        digest = hashlib.file_digest(file, 'sha256').hexdigest()
    evaluation = test_metrics()
    threshold = config['threshold']
    if (digest != config['pipeline_sha256'] or config['algorithm'] != 'random_forest'
        or config['feature_set'] != 'FS01' or tuple(config['base_features']) != FEATURES
        or config['pipeline'] != path.relative_to(ROOT).as_posix()
        or not 0 < threshold < 1 or threshold != evaluation['exact_locked_threshold']):
        raise ValueError('Pipeline, ngưỡng hoặc danh sách đặc trưng khác cấu hình đã khóa.')
    pipeline = joblib.load(path)
    if (list(pipeline.classes_) != [0, 1]
        or list(pipeline.named_steps['preprocessing'].get_feature_names_out()) != config['encoded_features']):
        raise ValueError('Đầu ra của pipeline khác cấu hình đã khóa.')
    return pipeline, threshold

def get_model():
    config = MODEL_DIR / 'selected_model.json'
    path = MODEL_DIR / 'random_forest.joblib'
    return load_locked_model(config, config.stat().st_mtime_ns, path, path.stat().st_mtime_ns)

def response_options():
    distributions = table(EDA, 'categorical_distributions')
    return {
        name: {int(row.code): row.category for row in part.itertuples() if row.code != 'BLANK'}
        for name, part in distributions.groupby('variable')
    }

def predict_hypothetical(values):
    """Kiểm tra 16 giá trị theo miền đã xác minh, sau đó chỉ gọi predict_proba."""
    if set(values) != set(FEATURES):
        raise ValueError('Hồ sơ phải có đúng 16 trường đầu vào.')
    categories = response_options()
    row = {}
    for name in FEATURES:
        value = values[name]
        if value is None or pd.isna(value):
            row[name] = np.nan
            continue
        number = float(value)
        if name in QUANTITATIVE:
            low, high, _ = QUANTITATIVE[name]
            valid = low <= number <= high and (name == 'BMI' or number.is_integer())
        else:
            valid = number in categories[name]
        if not valid:
            raise ValueError(f'{FEATURE_NAMES[name]} nằm ngoài miền đã kiểm tra.')
        row[name] = number
    pipeline, threshold = get_model()
    idx = list(pipeline.classes_).index(1)
    score = float(pipeline.predict_proba(pd.DataFrame([row], columns=FEATURES))[0, idx])
    if not 0 <= score <= 1:
        raise ValueError('Điểm lớp 1 của pipeline không hợp lệ.')
    return score, int(score >= threshold), threshold

