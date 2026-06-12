import streamlit as st

st.title("09 Domain")

if "composite" not in st.session_state:
    st.stop()

composite = st.session_state["composite"]

cutoff = st.number_input(
    "Ore Cutoff",
    value=1.0
)

composite["DOMAIN"] = composite[
    "GRADE_TC"
].apply(
    lambda x:
    "ORE"
    if x >= cutoff
    else "WASTE"
)

st.session_state["composite"] = composite