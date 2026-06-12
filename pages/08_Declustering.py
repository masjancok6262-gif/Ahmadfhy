import streamlit as st

st.title("08 Declustering")

if "composite" not in st.session_state:
    st.stop()

composite = st.session_state["composite"]

cell = st.number_input(
    "Cell Size",
    value=50
)

composite["XC"] = (
    composite["X"]/cell
).astype(int)

composite["YC"] = (
    composite["Y"]/cell
).astype(int)

count = composite.groupby(
    ["XC","YC"]
).size()

composite["WEIGHT"] = 1

st.session_state["composite"] = composite