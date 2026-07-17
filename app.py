import streamlit as st
import pandas as pd

from backend.memory import init_db
from utils.sidebar import show_sidebar

# ============================================
# INITIALIZE DATABASE
# ============================================

init_db()

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="Cyber Defense Copilot",
    page_icon="🛡️",
    layout="wide"
)

# ============================================
# SIDEBAR
# ============================================

show_sidebar()

# ============================================
# MAIN PAGE
# ============================================

st.title("🛡️ Cyber Defense Copilot")

st.markdown(
    """
# AI-Powered Cybersecurity Assistant

Cyber Defense Copilot is an intelligent cybersecurity platform designed for:

- SOC Analysts
- Security Engineers
- Penetration Testers
- System Administrators

It uses AI agents to automate:

- Threat Detection
- Phishing Detection
- Security Log Analysis
- Vulnerability Assessment
- Linux Security Guidance
- Incident Response
- Security Report Generation
- Investigation Memory
"""
)

st.info(
    "Select a module from the sidebar to start."
)

# ============================================
# DASHBOARD CARDS
# ============================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        label="Modules",
        value="8"
    )

with col2:

    st.metric(
        label="AI Agents",
        value="6"
    )

with col3:

    st.metric(
        label="Reports",
        value="PDF"
    )

with col4:

    st.metric(
        label="Status",
        value="🟢 Online"
    )

st.divider()

# ============================================
# FEATURES TABLE
# ============================================

st.subheader("📌 Platform Features")

features = [
    ["📊 SOC Analysis", "✅ Active"],
    ["📧 Phishing Detection", "✅ Active"],
    ["🛠️ Vulnerability Analyzer", "✅ Active"],
    ["🐧 Linux Security", "✅ Active"],
    ["🚨 Incident Response", "✅ Active"],
    ["🤖 AI Chatbot", "✅ Active"],
    ["📑 Reports", "✅ Active"],
    ["🧠 Investigation Memory", "✅ Active"]
]

df = pd.DataFrame(
    features,
    columns=[
        "Module",
        "Status"
    ]
)

st.table(df)

st.divider()

# ============================================
# FOOTER
# ============================================

st.caption(
    "Built using Streamlit, Gemini AI, SQLite, Plotly, and Python"
)