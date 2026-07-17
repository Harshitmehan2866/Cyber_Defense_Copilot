import streamlit as st

from backend.orchestrator import route_request
from backend.memory import save_investigation

from utils.pdf_generator import generate_pdf
from utils.sidebar import show_sidebar
show_sidebar()
st.title("🚨 Incident Response Assistant")

incident = st.text_area(
    "Describe the incident",
    placeholder="Example: Ransomware detected on Windows server..."
)

examples = [
    "Ransomware detected on a company server.",
    "Employee clicked a phishing email.",
    "Multiple failed SSH logins detected.",
    "Database server compromised."
]

selected = st.selectbox(
    "Try an example incident",
    examples
)

if st.button("🔍 Generate Response Plan"):

    final_incident = incident if incident else selected

    with st.spinner(
        "Generating response plan..."
    ):

        result = route_request(
            "incident",
            final_incident
        )

        save_investigation(
            "incident",
            final_incident,
            result
        )

    st.subheader(
        "🛡️ Incident Response Report"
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
            file_name="incident_response_report.pdf",
            mime="application/pdf"
        )