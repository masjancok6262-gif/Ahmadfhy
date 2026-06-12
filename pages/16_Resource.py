import streamlit as st

st.title("16 Resource")

block = st.session_state["blockmodel"]

grade_col = st.session_state["grade_col"]

SG = st.number_input(
    "Density",
    value=2.5
)

block_volume = st.session_state[
    "block_volume"
]

block["TONNAGE"] = (
    block_volume * SG
)
if "EST" not in block.columns:

    st.warning(
        "Run Estimation first"
    )

    st.stop()
block["METAL"] = (
    block["TONNAGE"]
    * block["EST"]
)

resource = (
    block.groupby("CLASS")
    .agg({
        "TONNAGE":"sum",
        "METAL":"sum"
    })
)

st.subheader(
    f"Resource Summary ({grade_col})"
)

st.dataframe(resource)