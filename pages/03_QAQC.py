import streamlit as st
from utils.check_data import get_grade_col

st.title("03 QAQC")

assay = st.session_state["assay"]

grade_col = get_grade_col()

st.write(
    assay.describe()
)

cv = (
    assay[grade_col].std()
    /
    assay[grade_col].mean()
)

st.metric(
    "Coefficient of Variation",
    round(cv,2)
)