import streamlit as st

from backend.memory import load_investigations

from utils.sidebar import show_sidebar
show_sidebar()

st.title("🧠 Investigation Memory")

rows = load_investigations()

if not rows:

    st.info(
        "No investigations saved yet."
    )

else:

    st.success(
        f"{len(rows)} investigations found"
    )

    for row in rows:

        st.subheader(
            f"{row[1].upper()} Analysis"
        )

        st.write(
            f"ID: {row[0]}"
        )

        with st.expander(
            "Input"
        ):

            st.write(
                row[2]
            )

        with st.expander(
            "Result"
        ):

            st.write(
                row[3]
            )

        st.divider()