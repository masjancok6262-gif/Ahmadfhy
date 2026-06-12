import streamlit as st

def get_grade_col():

    if "grade_col" not in st.session_state:

        st.error(
            "Grade column belum dipilih pada halaman Import."
        )

        st.stop()

    return st.session_state["grade_col"]