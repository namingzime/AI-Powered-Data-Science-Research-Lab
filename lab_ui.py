"""Shared Streamlit page shell for the two lab demos."""

import streamlit as st


def start_lab(title, lead):
    st.set_page_config(page_title=f"{title} | Research Lab", layout="wide")
    st.markdown("""
    <style>
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stAppViewContainer"] {
        background: radial-gradient(ellipse at 96% 0%, #292147 0%, #100f1c 52%);
    }
    .block-container { max-width: 1120px; padding-top: 2rem; }
    .lab-header { border-bottom: 1px solid #48405d; padding-bottom: 1rem; margin-bottom: 1rem; }
    .lab-header h1 { font-size: clamp(2rem, 5vw, 3.4rem); margin: .4rem 0; }
    .lab-header p { color: #cec5e2; margin: 0; }
    .lab-eyebrow { color: #c6a9ff; letter-spacing: .12em; font: 700 .8rem monospace; }
    [data-testid="stMetric"] { background: #201b32; padding: .85rem 1rem; border-radius: .65rem; }
    </style>
    """, unsafe_allow_html=True)
    st.markdown(f"""
    <div class="lab-header">
      <div class="lab-eyebrow">RESEARCH LAB / SYNTHETIC EXAMPLES</div>
      <h1>{title}</h1>
      <p>{lead}</p>
    </div>
    """, unsafe_allow_html=True)
