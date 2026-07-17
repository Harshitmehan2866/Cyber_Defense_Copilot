import streamlit as st

st.title("📊 Security Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Alerts",
        value="0",
        delta="0"
    )

with col2:
    st.metric(
        label="High Severity",
        value="0",
        delta="0"
    )

with col3:
    st.metric(
        label="Incidents",
        value="0",
        delta="0"
    )

with col4:
    st.metric(
        label="Resolved",
        value="0",
        delta="0"
    )

st.divider()

st.subheader("📈 Threat Overview")

st.info("Threat charts will appear here.")

st.subheader("⚠️ Recent Incidents")

st.warning("No incidents detected.")