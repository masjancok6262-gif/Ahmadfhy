import streamlit as st
import pandas as pd

st.title("17 Export")

if "blockmodel" not in st.session_state:
    st.warning("Run Estimation first")
    st.stop()

block = st.session_state["blockmodel"]

csv = block.to_csv(index=False)

st.download_button(
    "Download Block Model CSV",
    csv,
    "blockmodel.csv",
    "text/csv"
)

