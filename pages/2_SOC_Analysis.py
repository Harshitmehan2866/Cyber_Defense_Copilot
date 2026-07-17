import streamlit as st
import pandas as pd
import plotly.express as px

from backend.orchestrator import route_request
from backend.memory import save_investigation

from utils.parser import parse_logs
from utils.severity import get_severity
from utils.mitre_mapper import get_mitre_mapping
from utils.pdf_generator import generate_pdf

from utils.sidebar import show_sidebar

show_sidebar()

st.title("📊 SOC Analysis")

uploaded_file = st.file_uploader(
    "Upload firewall, Linux or Windows logs",
    type=["txt", "log", "csv"]
)

if uploaded_file:

    log_text = uploaded_file.read().decode("utf-8")

    stats = parse_logs(log_text)

    severity = get_severity(
        stats["failed"]
    )

    st.subheader("📄 Uploaded Logs")

    st.text_area(
        "Logs",
        log_text,
        height=200
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Logs",
        stats["total_logs"]
    )

    c2.metric(
        "Failed Logins",
        stats["failed"]
    )

    c3.metric(
        "Successful Logins",
        stats["success"]
    )

    c4.metric(
        "Severity",
        severity
    )

    st.subheader("📈 Threat Timeline")

    df = pd.DataFrame(
        stats["parsed_logs"]
    )

    if not df.empty:

        chart = px.histogram(
            df,
            x="timestamp",
            title="Threat Activity"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

    st.subheader(
        "🎯 MITRE ATT&CK Mapping"
    )

    mitre = pd.DataFrame(
        get_mitre_mapping()
    )

    st.dataframe(
        mitre,
        use_container_width=True
    )

    if st.button(
        "🔍 Analyze Logs"
    ):

        with st.spinner(
            "AI is analyzing..."
        ):

            result = route_request(
                "soc",
                log_text
            )

            save_investigation(
                "soc",
                log_text,
                result
            )

        st.subheader(
            "🛡️ AI Analysis"
        )

        st.markdown(
            result
        )

        pdf_path = generate_pdf(
            result
        )

        with open(
            pdf_path,
            "rb"
        ) as file:

            st.download_button(
                label="📄 Download PDF Report",
                data=file,
                file_name="security_report.pdf",
                mime="application/pdf"
            )