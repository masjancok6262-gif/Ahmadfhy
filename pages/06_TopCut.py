import streamlit as st

st.title("06 Top Cut")

if "dh_data" not in st.session_state:

    st.warning(
        "Run Desurvey first"
    )

    st.stop()

if "grade_col" not in st.session_state:

    st.warning(
        "Grade column not selected"
    )

    st.stop()

dh = st.session_state["dh_data"]

grade_col = st.session_state["grade_col"]

p = st.slider(
    "Top Cut Percentile",
    80,
    100,
    95
)

cut = dh[grade_col].quantile(
    p / 100
)

dh["GRADE_TC"] = dh[
    grade_col
].clip(
    upper=cut
)

st.session_state["dh_data"] = dh

st.metric(
    "Top Cut Value",
    round(cut,3)
)

st.dataframe(
    dh[
        [grade_col,"GRADE_TC"]
    ].head()
)