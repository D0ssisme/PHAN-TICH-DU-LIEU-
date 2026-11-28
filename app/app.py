"""Điểm vào Streamlit của Giai đoạn 9."""

from pathlib import Path
import sys

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
ROOT = APP_DIR.parent
if not sys.path or sys.path[0] != str(ROOT):
    sys.path.insert(0, str(ROOT))

from app.views import data_explorer, explainability, hypothetical_profile, model_evaluation, overview

st.set_page_config(page_title='BRFSS 2024 · Phân tích đái tháo đường', layout='wide',
                   initial_sidebar_state='auto')
css = (APP_DIR / 'assets/style.css').read_text(encoding='utf-8-sig')
st.markdown(f'<style>{css}</style>', unsafe_allow_html=True)

pages = {
    'Tổng quan': overview,
    'Khám phá dữ liệu': data_explorer,
    'Đánh giá mô hình': model_evaluation,
    'Giải thích mô hình': explainability,
    'Mô phỏng hồ sơ': hypothetical_profile,
}
with st.sidebar:
    st.markdown(
        '<div class="brand"><div class="brand-mark" aria-hidden="true">B</div>'
        '<div><strong>BRFSS 2024</strong><span>Phân tích dữ liệu sức khỏe</span></div></div>',
        unsafe_allow_html=True,
    )
    page = st.radio('Điều hướng', tuple(pages), label_visibility='collapsed', key='navigation')
    st.markdown('<div class="sidebar-footer">Đại học Sài Gòn<br>Đồ án Phân tích dữ liệu</div>',
                unsafe_allow_html=True)
try:
    pages[page]()
except (FileNotFoundError, OSError, ValueError, KeyError) as exc:
    st.error(f'Không thể mở kết quả đã lưu. {exc}')
