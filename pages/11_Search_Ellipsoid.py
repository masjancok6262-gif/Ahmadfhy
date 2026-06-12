import streamlit as st

st.title("11 Search Ellipsoid")

major = st.number_input(
    "Major",
    value=150
)

semi = st.number_input(
    "Semi Major",
    value=100
)

minor = st.number_input(
    "Minor",
    value=50
)

st.session_state["search"] = {
    "major":major,
    "semi":semi,
    "minor":minor
}