import streamlit as st
from utils.check_data import get_grade_col

st.title("02 Drillhole Validation")

if "assay" not in st.session_state:
    st.stop()

assay = st.session_state["assay"]

grade_col = get_grade_col()

st.subheader("Duplicate Sample")

st.metric(
    "Duplicates",
    assay.duplicated().sum()
)

st.subheader("Missing Values")

st.dataframe(
    assay.isnull().sum().reset_index()
)

st.subheader("Negative Grade")

neg = assay[
    assay[grade_col] < 0
]

st.dataframe(neg)