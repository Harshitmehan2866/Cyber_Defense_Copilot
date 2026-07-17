import streamlit as st

from backend.orchestrator import route_request
from backend.memory import save_investigation

from utils.pdf_generator import generate_pdf
from utils.sidebar import show_sidebar

show_sidebar()
st.title("🐧 Linux Security Assistant")

command = st.text_input(
    "Enter Linux command",
    placeholder="Example: chmod 777 file.txt"
)

examples = [
    "chmod 777 file.txt",
    "sudo rm -rf /",
    "chown user:group file.txt",
    "ls -l",
]

selected = st.selectbox(
    "Try an example",
    examples
)

if st.button("🔍 Analyze Command"):

    final_command = command if command else selected

    with st.spinner(
        "Analyzing command..."
    ):

        result = route_request(
            "linux",
            final_command
        )

        save_investigation(
            "linux",
            final_command,
            result
        )

    st.subheader(
        "🛡️ Security Analysis"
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
            file_name="linux_security_report.pdf",
            mime="application/pdf"
        )