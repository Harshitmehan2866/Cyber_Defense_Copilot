import streamlit as st

from backend.orchestrator import route_request
from backend.memory import save_investigation

from utils.pdf_generator import generate_pdf

from utils.sidebar import show_sidebar
show_sidebar()
st.title("🤖 Cyber Defense Chatbot")

if "messages" not in st.session_state:

    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

prompt = st.chat_input(
    "Ask a cybersecurity question..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message(
        "user"
    ):

        st.markdown(
            prompt
        )

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Thinking..."
        ):

            response = route_request(
                "chat",
                prompt
            )

            save_investigation(
                "chat",
                prompt,
                response
            )

        st.markdown(
            response
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    pdf_path = generate_pdf(
        response
    )

    with open(
        pdf_path,
        "rb"
    ) as file:

        st.download_button(
            label="📄 Download Response",
            data=file,
            file_name="chat_response.pdf",
            mime="application/pdf"
        )