import streamlit as st

st.title("🔒 OWASP Scanner")

uploaded_code = st.file_uploader(
    "Upload source code",
    type=["py", "js", "java", "php"]
)

if uploaded_code:
    st.success(f"Uploaded: {uploaded_code.name}")