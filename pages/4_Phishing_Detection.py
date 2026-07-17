import streamlit as st

from backend.orchestrator import route_request
from backend.memory import save_investigation

from utils.pdf_generator import generate_pdf
from utils.sidebar import show_sidebar

show_sidebar()

st.title("📧 Phishing Detection")

uploaded_file = st.file_uploader(
    "Upload TXT or EML file",
    type=["txt", "eml"]
)

if uploaded_file:

    email_text = uploaded_file.read().decode("utf-8")

    st.subheader("📄 Uploaded Email")

    st.text_area(
        "Email Content",
        email_text,
        height=250
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Emails Scanned",
        1
    )

    col2.metric(
        "Threat Score",
        "Pending"
    )

    col3.metric(
        "Risk Level",
        "Unknown"
    )

    if st.button(
        "🔍 Analyze Email"
    ):

        with st.spinner(
            "AI is analyzing the email..."
        ):

            result = route_request(
                "phishing",
                email_text
            )

            save_investigation(
                "phishing",
                email_text,
                result
            )

        st.subheader(
            "🛡️ Phishing Analysis"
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
                file_name="phishing_report.pdf",
                mime="application/pdf"
            )