"""Thành phần giao diện và định dạng biểu đồ."""

from html import escape

import plotly.graph_objects as go
import streamlit as st

NAVY = '#14233B'
BLUE = '#3659A0'
TEAL = '#00858B'
GREEN = '#40C9AD'
ORANGE = '#DD8053'
MUTED = '#597086'
GRID = '#E9EFF5'
PALE = '#B5D8DC'

def percent(value, digits=1):
    return f'{100 * value:.{digits}f}'.replace('.', ',') + '%'

def decimal(value, digits=3):
    return f'{value:.{digits}f}'.replace('.', ',')

def count(value):
    return f'{int(value):,}'.replace(',', '.')

def heading(title, description):
    st.title(title)
    st.markdown(f'<p class="page-description">{escape(description)}</p>', unsafe_allow_html=True)

def hero(rows, positive):
    st.markdown(f'''
    <section class="dashboard-hero">
      <div class="hero-copy">
        <span class="hero-kicker">BRFSS 2024</span>
        <h1>Tiền sử đái tháo đường</h1>
        <p>Khám phá dữ liệu khảo sát sức khỏe và kết quả phân loại tiền sử chẩn đoán tự khai báo.</p>
      </div>
      <div class="hero-stat">
        <div class="hero-stat-label">Testing độc lập</div>
        <strong>{count(rows)}</strong>
        <span>{percent(positive)} mang nhãn 1</span>
      </div>
    </section>''', unsafe_allow_html=True)

def metric_cards(items):
    columns = st.columns(len(items))
    for column, (label, value, detail) in zip(columns, items):
        column.markdown(f'''
        <div class="metric-card">
          <span>{escape(label)}</span><strong>{escape(value)}</strong>
          <p>{escape(detail)}</p>
        </div>''', unsafe_allow_html=True)

def style(fig, height=325, xlabel=None, ylabel=None):
    fig.update_layout(template='plotly_white', height=height, paper_bgcolor='#FFFFFF',
                      plot_bgcolor='#FFFFFF', font=dict(family='Inter, Segoe UI, Arial, sans-serif',
                                                        size=13, color=NAVY),
                      margin=dict(l=12, r=23, t=13, b=8),
                      hoverlabel=dict(bgcolor=NAVY, font_color='white'),
                      legend=dict(orientation='h', yanchor='bottom', y=1.01, x=0))
    fig.update_xaxes(title_text=xlabel, gridcolor=GRID, zeroline=False, automargin=True)
    fig.update_yaxes(title_text=ylabel, gridcolor=GRID, zeroline=False, automargin=True)
    return fig

def horizontal(names, values, *, colors=TEAL, height=310, xlabel=None, as_percent=False):
    chart = go.Figure(go.Bar(y=names, x=values, orientation='h', marker_color=colors,
                             text=[percent(v) if as_percent else decimal(v) for v in values],
                             textposition='outside', cliponaxis=False,
                             hovertemplate='%{y}<br>%{text}<extra></extra>'))
    chart.update_yaxes(autorange='reversed', showgrid=False)
    chart.update_xaxes(tickformat='.0%' if as_percent else '.2f',
                       range=[min(0, min(values)*1.2), max(max(values)*1.20, .005)])
    return style(chart, height, xlabel=xlabel)

def show_chart(fig, key):
    st.plotly_chart(fig, width='stretch', theme=None, key=key,
                    config={'displayModeBar': False, 'scrollZoom': False})

def matrix_chart(row):
    z = [[int(row.tn), int(row.fp)], [int(row.fn), int(row.tp)]]
    norm = [[x / sum(group) for x in group] for group in z]
    text = [[f'{count(x)}<br>{percent(part)}' for x, part in zip(group, ratios)]
            for group, ratios in zip(z, norm)]
    fig = go.Figure(go.Heatmap(z=norm, x=['Dự đoán 0','Dự đoán 1'], y=['Nhãn thực 0','Nhãn thực 1'],
                               text=text, texttemplate='%{text}', showscale=False, zmin=0, zmax=1,
                               colorscale=[[0,'#EFF8F7'],[.5,'#71CEBD'],[1,'#008385']],
                               hovertemplate='%{y} · %{x}<br>%{text}<extra></extra>'))
    fig.update_yaxes(autorange='reversed')
    return style(fig, 278)

