
"""Các màn hình dùng bảng tổng hợp của EDA và Model Evaluation."""

import json

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from app.components import (
    BLUE, GREEN, ORANGE, PALE, TEAL, count, decimal, heading, hero, horizontal,
    matrix_chart, metric_cards, percent, show_chart, style,
)
from app.data import (
    EDA, EVALUATION, FEATURE_NAMES, FEATURES, GROUPS, MODEL_NAMES, QUANTITATIVE,
    predict_hypothetical, response_options, table, test_metrics,
)

def overview():
    result = test_metrics()
    locked = result['locked']
    hero(result['test_rows'], (locked['tp'] + locked['fn']) / result['test_rows'])
    metric_cards([
        ('Average Precision', decimal(locked['ap'], 4), 'Random Forest · Testing'),
        ('ROC-AUC', decimal(locked['roc_auc'], 4), 'Khả năng xếp hạng'),
        ('Recall', percent(locked['recall'], 2), 'Tỷ lệ nhận diện đúng nhãn 1'),
        ('F1-score', decimal(locked['f1'], 4), 'Tại ngưỡng đã khóa'),
    ])
    left, right = st.columns([1.4, 1])
    with left:
        with st.container(border=True):
            st.subheader('So sánh mô hình')
            st.caption('Average Precision trên cùng tập Testing')
            ranked = table(EVALUATION, 'test_default_threshold_results').sort_values('ap', ascending=False)
            colors = [TEAL if algo == 'random_forest' else PALE for algo in ranked.algorithm]
            show_chart(horizontal(ranked.algorithm.map(MODEL_NAMES).tolist(), ranked.ap.tolist(),
                                  colors=colors, height=278, xlabel='Average Precision'), 'overview_ap')
    with right:
        with st.container(border=True):
            st.subheader('Ma trận nhầm lẫn')
            st.caption(f'Random Forest · Ngưỡng {decimal(locked["threshold"], 6)} · Chuẩn hóa theo nhãn thực')
            show_chart(matrix_chart(pd.Series(locked)), 'overview_matrix')
    st.caption('BRFSS 2024 · Chỉ số không trọng số trên mẫu nghiên cứu. Nhãn 1 ghi nhận tiền sử chẩn đoán tự khai báo.')
    with st.expander('Nguồn dữ liệu và phạm vi'):
        st.markdown(
            'Dashboard dùng các bảng tổng hợp đã lưu ở Giai đoạn 5 và 8. '
            'Phân hoạch cố định 70/15/15 gồm 309.353 Training, 66.290 Validation và 66.291 Testing. '
            'Điểm của mô hình chỉ dùng để minh họa bài toán phân loại trong đồ án. '
            '[Dữ liệu và tài liệu CDC](https://www.cdc.gov/brfss/annual_data/annual_2024.html) · '
            '[Bản CSV trên Kaggle](https://www.kaggle.com/datasets/rudritarahman/cdc-brfss-survey-data-2024)'
        )

def data_explorer():
    heading('Khám phá dữ liệu', 'Phân bố và tỷ lệ nhãn trên Training. Mỗi tỷ lệ dùng số bản ghi của chính nhóm đó.')
    field = st.selectbox('Đặc trưng', FEATURES, format_func=FEATURE_NAMES.__getitem__, key='eda_feature')
    result = table(EDA, 'bivariate_analysis')
    subset = result.loc[result.variable.eq(field) & result.n.gt(0)].copy()
    valid = int(subset.valid_total.iloc[0])
    missing = int(subset.missing_total.iloc[0])
    metric_cards([('Có quan sát', count(valid), 'Training'),
                  ('Ô thiếu', count(missing), 'Giữ nguyên trong tập cơ sở'),
                  ('Tỷ lệ thiếu', percent(missing / (missing + valid), 2), FEATURE_NAMES[field])])
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            st.subheader('Số bản ghi theo nhóm')
            fig = go.Figure(go.Bar(x=subset.category, y=subset.n, marker_color=TEAL,
                                   hovertemplate='%{x}<br>%{y:,} bản ghi<extra></extra>'))
            show_chart(style(fig, 310, ylabel='Số bản ghi'), 'eda_counts')
    with right:
        with st.container(border=True):
            st.subheader('Tỷ lệ nhãn 1 theo nhóm')
            show_chart(horizontal(subset.category.tolist(), (subset.label_1_pct/100).tolist(),
                                  as_percent=True, height=310, xlabel='Tỷ lệ trong nhóm'), 'eda_rates')
    st.caption('Nhóm dưới 50 bản ghi có tỷ lệ kém ổn định. Kết quả mô tả mẫu, không điều chỉnh trọng số khảo sát.')
    st.dataframe(subset[['category', 'n', 'label_0', 'label_1', 'label_1_pct', 'small_n']],
                 width='stretch', hide_index=True,
                 column_config={'category':'Nhóm', 'n':'Số dòng', 'label_0':'Nhãn 0',
                                'label_1':'Nhãn 1', 'label_1_pct':'Nhãn 1 (%)', 'small_n':'Dưới 50 dòng'})

def model_evaluation():
    heading('Đánh giá mô hình', 'So sánh năm pipeline trên Testing. Chuyển ngưỡng chỉ thay đổi cách xem kết quả đã lưu.')
    select_left, select_right = st.columns(2)
    with select_left:
        model = st.selectbox('Mô hình', list(MODEL_NAMES), index=3, format_func=MODEL_NAMES.__getitem__,
                             key='eval_model')
    with select_right:
        protocol = st.radio('Giao thức ngưỡng', ['locked', 'default'],
                            format_func={'locked':'Đã khóa trên Validation','default':'Mặc định 0,5'}.__getitem__,
                            horizontal=True, key='eval_protocol')
    metrics = table(EVALUATION, 'test_model_comparison')
    selected = metrics.loc[metrics.algorithm.eq(model)]
    matches = selected.loc[selected.protocol.eq(protocol)]
    row = (selected if matches.empty else matches).iloc[0]
    if matches.empty:
        st.caption('DummyClassifier giữ ngưỡng mặc định và dự đoán lớp chiếm đa số.')
    metric_cards([('AP', decimal(row.ap, 4), 'Xếp hạng trên Testing'),
                  ('Recall', percent(row.recall, 2), 'Trong các bản ghi nhãn 1'),
                  ('Precision', percent(row.precision, 2), 'Trong các dự đoán nhãn 1'),
                  ('F1-score', decimal(row.f1, 4), f'Ngưỡng {decimal(row.threshold, 6)}')])
    left, right = st.columns([1, 1.25])
    with left:
        with st.container(border=True):
            st.subheader('Ma trận nhầm lẫn')
            show_chart(matrix_chart(row), 'eval_matrix')
    with right:
        with st.container(border=True):
            st.subheader('AP qua các tập')
            comp = table(EVALUATION, 'validation_vs_test')
            comp = comp.loc[comp.algorithm.eq(model) & comp.protocol.eq(row.protocol)].iloc[0]
            fig = go.Figure(go.Bar(x=['CV Training', 'Validation', 'Testing'],
                                   y=[comp.cv_ap_mean, comp.validation_ap, comp.test_ap],
                                   marker_color=[PALE, BLUE, TEAL],
                                   texttemplate='%{y:.4f}', textposition='outside'))
            fig.update_yaxes(range=[0, .58])
            show_chart(style(fig, 278, ylabel='Average Precision'), 'eval_partitions')
    with st.expander('Bảng chỉ số Testing của cả năm mô hình'):
        available = metrics.loc[metrics.protocol.eq(protocol)]
        if protocol == 'locked':
            available = pd.concat([available, metrics.loc[metrics.algorithm.eq('dummy_classifier')]])
        display = available.assign(algorithm=available.algorithm.map(MODEL_NAMES))
        st.dataframe(display[['algorithm','threshold','accuracy','balanced_accuracy','precision','recall',
                              'specificity','f1','roc_auc','ap','tp','tn','fp','fn']],
                     width='stretch', hide_index=True,
                     column_config={'algorithm':'Mô hình','threshold':'Ngưỡng','accuracy':'Accuracy',
                                    'balanced_accuracy':'Balanced accuracy','specificity':'Specificity'})

    st.subheader('Tỷ lệ lỗi theo nhóm')
    st.caption('Random Forest tại ngưỡng đã khóa. Mẫu số của FPR là nhãn 0 trong nhóm, của FNR là nhãn 1.')
    fields = {'_AGEG5YR':'Nhóm tuổi', '_SEX':'Giới tính ghi nhận', 'BMI':'Nhóm BMI',
              'GENHLTH':'Sức khỏe tổng quát', 'comorbidity':'Bệnh đồng mắc',
              'missingness':'Số trường thiếu', 'INCOME3':'Nhóm thu nhập'}
    subgroup = st.selectbox('Phân nhóm theo', list(fields), format_func=fields.__getitem__, key='eval_subgroup')
    groups = table(EVALUATION, 'subgroup_performance')
    groups = groups.loc[groups.variable.eq(subgroup)].copy()
    if subgroup == '_AGEG5YR':
        order = [f'{start}–{end}' for start,end in [(18,24), *[(i,i+4) for i in range(25,80,5)]]] + ['80+', 'Thiếu']
        groups = groups.sort_values('group', key=lambda col: col.map(dict(zip(order,range(len(order))))))
    groups['shown'] = [f'{name} *' if small else name for name,small in zip(groups.group,groups.small_group_or_class)]
    fig = go.Figure()
    for col, label, color in [('fpr','Dương tính giả (FPR)',ORANGE),('fnr','Âm tính giả (FNR)',BLUE)]:
        fig.add_bar(name=label, y=groups.shown, x=groups[col], orientation='h', marker_color=color,
                    customdata=groups[['n','label_0','label_1']],
                    hovertemplate='%{y}<br>%{x:.1%}<br>n=%{customdata[0]:,}<br>Nhãn 0: %{customdata[1]:,}<br>Nhãn 1: %{customdata[2]:,}<extra></extra>')
    fig.update_layout(barmode='group')
    fig.update_yaxes(autorange='reversed')
    fig.update_xaxes(tickformat='.0%', range=[0,1])
    show_chart(style(fig, max(275, 37*len(groups)+66), xlabel='Tỷ lệ trong lớp tương ứng'), 'eval_subgroups')
    st.caption('* Nhóm dưới 50 bản ghi hoặc một lớp dưới 20 bản ghi. Ô thiếu mẫu số được để trống.')

def explainability():
    heading('Giải thích mô hình', 'Đóng góp của đặc trưng vào điểm Random Forest đã khóa trên BRFSS 2024.')
    methods = {
        'SHAP':('grouped_shap_importance','mean_abs_grouped_shap','Trung bình |SHAP gộp theo biến gốc|',
                '1.000 dòng Testing phân tầng. Cộng các giá trị SHAP có dấu cùng biến gốc trước khi lấy trị tuyệt đối.'),
        'Permutation Importance':('permutation_importance','mean_ap_loss','Mức giảm AP sau xáo cột',
                                  '5.000 dòng Testing phân tầng, 5 lượt xáo cho mỗi biến.'),
        'Feature Importance (MDI)':('grouped_feature_importance','importance','Tỷ trọng giảm impurity',
                                    'Tổng hợp từ các cột mã hóa của rừng. Có thể ưu tiên biến có nhiều điểm chia.'),
    }
    method = st.radio('Phương pháp', list(methods), horizontal=True, key='importance_method')
    source, field, unit, description = methods[method]
    st.caption(description)
    result = table(EVALUATION, source).sort_values(field, ascending=False)
    with st.container(border=True):
        show_chart(horizontal(result.variable.map(FEATURE_NAMES).tolist(), result[field].tolist(),
                              height=515, xlabel=unit), 'explain_importance')
    st.subheader('Kịch bản What-if đã thực nghiệm')
    what_if = table(EVALUATION, 'what_if_analysis')
    scenario = st.selectbox('Nhóm kịch bản', what_if.scenario.unique().tolist(), key='explain_scenario')
    rows = what_if.loc[what_if.scenario.eq(scenario)]
    changes = [
        ', '.join(f'{k}={v:g}' for k,v in json.loads(row).items())
        for row in rows.changed_core_values_after
    ]
    fig = go.Figure(go.Scatter(x=rows.profile,y=rows.score,mode='lines+markers',
                               line=dict(color=TEAL,width=2), text=changes,
                               customdata=rows.support_training,
                               hovertemplate='%{x}<br>%{text}<br>Điểm: %{y:.4f}<br>Hỗ trợ Training: %{customdata}<extra></extra>'))
    fig.add_hline(y=float(rows.threshold.iloc[0]), line_dash='dash', line_color=ORANGE,
                  annotation_text='Ngưỡng khóa')
    fig.add_hline(y=float(rows.base_score.iloc[0]), line_dash='dot', line_color=BLUE,
                  annotation_text='Hồ sơ gốc')
    show_chart(style(fig,300,xlabel='Mã hồ sơ giả định',ylabel='Điểm lớp 1'), 'explain_what_if')
    st.dataframe(rows.assign(changes=changes)[['profile','changes','base_score','score','support_training']],
                 hide_index=True, width='stretch',
                 column_config={'profile':'Hồ sơ','changes':'Giá trị thử','base_score':'Điểm gốc',
                                'score':'Điểm kịch bản','support_training':'Hỗ trợ Training'})
    st.caption('Thay đổi điểm trong kịch bản mô tả phản ứng của mô hình trên hồ sơ giả định.')

def hypothetical_profile():
    heading('Mô phỏng hồ sơ', 'Điều chỉnh 16 trường của một hồ sơ giả định và xem phản ứng của Random Forest.')
    st.info('Chỉ nhập hồ sơ giả định. Điểm dự đoán minh họa tiền sử chẩn đoán tự khai báo trong BRFSS. '
            'Mô hình chưa được kiểm chứng lâm sàng hoặc xác thực trên người Việt Nam.')
    profiles = table(EVALUATION, 'what_if_analysis').set_index('profile')
    preset = st.selectbox('Hồ sơ mẫu', list(profiles.index),
                          format_func=lambda code: f'{code} · {profiles.at[code, "scenario"]}',
                          key='demo_preset')
    baseline = profiles.loc[preset]
    categories = response_options()
    with st.form(f'hypothetical_{preset}'):
        values = {}
        left,right = st.columns(2)
        for column, pairs in zip([left,right],[list(GROUPS.items())[:2],list(GROUPS.items())[2:]]):
            with column:
                for label, fields in pairs:
                    st.subheader(label)
                    for field in fields:
                        widget_key = f'demo_{preset}_{field}'
                        if field in QUANTITATIVE:
                            minimum, maximum, step = QUANTITATIVE[field]
                            value = float(baseline[field]) if field == 'BMI' else int(baseline[field])
                            measured = st.number_input(FEATURE_NAMES[field], min_value=minimum,
                                                       max_value=maximum, value=value, step=step,
                                                       key=widget_key)
                            unknown = st.checkbox(f'Không rõ · {field}', key=f'{widget_key}_unknown')
                            values[field] = None if unknown else measured
                        else:
                            labels = categories[field]
                            options = ['unknown', *labels]
                            choice = st.selectbox(FEATURE_NAMES[field], options,
                                                  index=options.index(int(baseline[field])),
                                                  format_func=lambda item, mapping=labels:
                                                  'Không rõ / bỏ trống' if item == 'unknown' else mapping[item],
                                                  key=widget_key)
                            values[field] = None if choice == 'unknown' else choice
        submit = st.form_submit_button('Tính điểm mô hình', type='primary')
    if submit:
        try:
            score, prediction, threshold = predict_hypothetical(values)
        except (FileNotFoundError, ValueError, OSError) as exc:
            st.error(f'Không thể tính điểm cho hồ sơ. {exc}')
            return
        st.subheader('Kết quả hồ sơ giả định')
        metric_cards([('Điểm lớp 1', decimal(score, 4), 'Đầu ra của Random Forest'),
                      ('Nhãn mô hình', str(prediction), '1 nếu điểm đạt ngưỡng'),
                      ('Ngưỡng đã khóa', decimal(threshold, 6), 'Chọn từ Validation')])
        st.caption(f'{sum(value is None for value in values.values())} trường bỏ trống được xử lý theo pipeline đã lưu.')
