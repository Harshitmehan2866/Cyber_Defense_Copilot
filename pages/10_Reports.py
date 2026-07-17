import streamlit as st
import os

from utils.sidebar import show_sidebar
show_sidebar()

st.title("📑 Generated Reports")

report_folder = "reports"

# Create reports folder if it doesn't exist
os.makedirs(
    report_folder,
    exist_ok=True
)

files = sorted(
    os.listdir(report_folder),
    reverse=True
)

if len(files) == 0:

    st.info(
        "No reports generated yet."
    )

else:

    st.success(
        f"{len(files)} report(s) found"
    )

    for file in files:

        path = os.path.join(
            report_folder,
            file
        )

        st.subheader(file)

        with open(
            path,
            "rb"
        ) as pdf:

            st.download_button(
                label="📄 Download Report",
                data=pdf,
                file_name=file,
                mime="application/pdf",
                key=file
            )