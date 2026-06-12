import streamlit as st

st.title("15 Classification")

if "blockmodel" not in st.session_state:

    st.warning(
        "Run Estimation first"
    )

    st.stop()

block = st.session_state["blockmodel"]

if "VAR" not in block.columns:

    st.warning(
        "VAR column not found"
    )

    st.stop()

def classify(v):

    if v < 0.3:
        return "MEASURED"

    elif v < 0.6:
        return "INDICATED"

    return "INFERRED"

block["CLASS"] = block["VAR"].apply(classify)

st.session_state["blockmodel"] = block

st.subheader("Classification Summary")

st.dataframe(
    block["CLASS"]
    .value_counts()
    .reset_index()
)

st.subheader("Classified Blocks")

st.dataframe(
    block[
        ["EST","VAR","CLASS"]
    ].head(100)
)