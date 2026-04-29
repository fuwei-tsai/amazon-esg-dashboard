# ESG_app.py
# ESG Dashboard for Amazon - Workstream B Perspective 
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. Page Configuration
st.set_page_config(page_title="Amazon ESG Internal Insights", layout="wide")
st.title("Amazon ESG Workflow Integration Dashboard (Workstream B)")
st.markdown("""
This dashboard integrates Natural Language Processing (NLP) insights to identify 
**Environmental Greenwashing Risks** and **Strategic Engagement Entry Points**.
""")

# 2. Dataset Preparation
@st.cache_data
def load_data():
    df_trend = pd.DataFrame({
        'Year': [2019, 2020, 2021, 2022, 2023, 2024],
        'Environmental (E) GW Risk': [0.16, 0.15, 0.12, 0.09, 0.16, 0.17],
        'Social (S) GW Risk': [0.14, 0.09, 0.10, 0.06, 0.14, 0.10],
        'Governance (G) GW Risk': [0.06, 0.08, 0.08, 0.00, 0.06, 0.06],
        'Environmental (E) Sentiment Delta': [0.31, 0.55, 0.17, 0.23, 0.01, 0.65],
        'Social (S) Sentiment Delta': [0.85, 0.86, 0.88, 0.59, 0.79, 0.82],
        'Governance (G) Sentiment Delta': [0.12, 0.15, 0.14, 0.08, 0.05, 0.09]  # <--- 補上這行
    })
    
    df_peer = pd.DataFrame({
        'Metric': ['Composite Score', 'Specificity', 'Pillar Breadth', 'Inverse GW Risk', 'Inverse Boilerplate'],
        'Amazon': [0.72, 0.21, 0.86, 0.88, 0.96],
        'Microsoft': [0.70, 0.20, 0.79, 0.86, 0.97]
    })
    return df_trend, df_peer

df_trend, df_peer = load_data()

# 3. Interactive Tabs
tab1, tab2, tab3 = st.tabs(["📉 GW Risk Trends", "⚖️ Report vs. Call Sentiment Delta", "🎯 Peer Benchmarking"])

# --- Tab 1: Greenwashing Risk Trends ---
with tab1:
    st.subheader("ESG Pillar Greenwashing Risk Trends (2019-2024)")
    
    # CRITICAL FIX: 'Governance (G) GW Risk' is now included in the y-axis list below!
    fig1 = px.line(df_trend, x='Year', 
                   y=['Environmental (E) GW Risk', 'Social (S) GW Risk', 'Governance (G) GW Risk'], 
                   markers=True, 
                   color_discrete_sequence=['#27AE60', '#2980B9', '#8E44AD'])
    
    fig1.update_layout(yaxis_title="GW Risk Score", xaxis_title="Reporting Year", legend_title_text="ESG Pillar")
    st.plotly_chart(fig1, use_container_width=True)
    st.error("""
    💡 **Integration Insights (Workstream A & C):** Environmental risk surged to 0.17 in 2024. Recommend verifying if capital allocation for 
    renewables and Scope 3 emissions reduction aligns with current public messaging.
    """)

# --- Tab 2: Report vs. Call Sentiment Delta (The "Say-Do" Gap) ---
with tab2:
    st.subheader("Testing the 'Say-Do Gap' in Executive Public Statements")
    fig2 = px.bar(df_trend, x='Year', 
                  y=['Environmental (E) Sentiment Delta', 
                     'Social (S) Sentiment Delta', 
                     'Governance (G) Sentiment Delta'], 
                  barmode='group',
                  color_discrete_sequence=['#2ecc71', '#3498db', '#8E44AD']) 
    
    fig2.update_layout(yaxis_title="Sentiment Delta", xaxis_title="Year")
    
    # Alert threshold at 0.15
    fig2.add_hline(y=0.15, line_dash="dash", line_color="red", 
                   annotation_text="GW Alert Threshold (0.15)")
    st.plotly_chart(fig2, use_container_width=True)
    st.warning("""
    💡 **Integration Insights (Workstream C):** Social (S) issues consistently exceed the alert threshold. The Environmental (E) gap 
    spiked abnormally in 2024 (+0.65). These discrepancies identify primary targets 
    for the Engagement Strategy.
    """)

# --- Tab 3: Peer Benchmarking ---
with tab3:
    st.subheader("2024 Disclosure Quality: Amazon vs. Microsoft")
    # Radar Chart
    fig3 = go.Figure()
    fig3.add_trace(go.Scatterpolar(
        r=df_peer['Amazon'], 
        theta=df_peer['Metric'], 
        fill='toself', 
        name='Amazon', 
        line_color='#F39C12'
    ))
    fig3.add_trace(go.Scatterpolar(
        r=df_peer['Microsoft'], 
        theta=df_peer['Metric'], 
        fill='toself', 
        name='Microsoft', 
        line_color='#8E44AD'
    ))
    fig3.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 1])), 
        showlegend=True
    )
    st.plotly_chart(fig3, use_container_width=True)
    st.info("""
    💡 **Integration Insights:** Both peers perform poorly in "Specificity" (~0.20), far below the 0.30 target. 
    While Amazon slightly leads in composite scores, the systemic lack of substantive 
    quantitative data requires demanding concrete "Transition Plans" during engagement.
    """)