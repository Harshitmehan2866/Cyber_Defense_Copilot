import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.title("🛡️ Cyber Defense Copilot")

        st.markdown("---")

        st.success("System Status: Online")

        st.markdown(
            """
            ### Modules

            📊 SOC Analysis

            📧 Phishing Detection

            🛠️ Vulnerability Scanner

            🐧 Linux Security

            🚨 Incident Response

            🤖 Chatbot

            📑 Reports

            🧠 Memory
            """
        )

        st.markdown("---")

        st.caption(
            "Built with Streamlit + Gemini AI"
        )