import streamlit as st
import pandas as pd

st.title("07 Compositing")

if "dh_data" not in st.session_state:

    st.warning(
        "Run Top Cut first"
    )

    st.stop()

dh = st.session_state["dh_data"]

if "GRADE_TC" not in dh.columns:

    st.warning(
        "GRADE_TC not found. Run Top Cut first."
    )

    st.stop()

comp_length = st.number_input(
    "Composite Length",
    value=1.0
)

dh["COMP"] = (
    dh["MID"] // comp_length
).astype(int)

composite = (
    dh.groupby(
        ["HOLEID","COMP"]
    )
    .agg({
        "GRADE_TC":"mean",
        "X":"mean",
        "Y":"mean",
        "ZMID":"mean"
    })
    .reset_index()
)

st.session_state["composite"] = composite

st.success(
    f"{len(composite)} composites created"
)

st.dataframe(
    composite.head()
)