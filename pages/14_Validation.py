import streamlit as st

st.title("14 Validation")

block = st.session_state["blockmodel"]
comp = st.session_state["composite"]

st.metric(
    "Sample Mean",
    round(
        comp["GRADE_TC"].mean(),
        3
    )
)

st.metric(
    "Block Mean",
    round(
        block["EST"].mean(),
        3
    )
)