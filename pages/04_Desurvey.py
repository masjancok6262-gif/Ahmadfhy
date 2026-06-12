import streamlit as st
import pandas as pd

st.title("04 Desurvey")

required = [
    "collar",
    "assay",
    "collar_cols",
    "assay_cols"
]

missing = [
    x for x in required
    if x not in st.session_state
]

if missing:
    st.error(
        f"Missing data: {', '.join(missing)}"
    )
    st.stop()

collar = st.session_state["collar"]
assay = st.session_state["assay"]

# mapping kolom dari halaman import
c = st.session_state["collar_cols"]
a = st.session_state["assay_cols"]

st.write("Collar Mapping")
st.write(c)

st.write("Assay Mapping")
st.write(a)

collar_use = collar[
    [
        c["holeid"],
        c["x"],
        c["y"],
        c["z"]
    ]
].copy()

collar_use.columns = [
    "HOLEID",
    "X",
    "Y",
    "Z"
]

dh = assay.merge(
    collar_use,
    left_on=a["holeid"],
    right_on="HOLEID",
    how="left"
)

dh["MID"] = (
    dh[a["from"]] +
    dh[a["to"]]
) / 2

dh["ZMID"] = (
    dh["Z"] -
    dh["MID"]
)

st.session_state["dh_data"] = dh

st.success(
    f"Desurvey completed ({len(dh)} samples)"
)

st.dataframe(dh.head())