import streamlit as st
import pandas as pd
import numpy as np

st.title("12 Block Model")

dx = st.number_input(
    "Block X",
    value=25
)

dy = st.number_input(
    "Block Y",
    value=25
)

dz = st.number_input(
    "Block Z",
    value=5
)

x = np.arange(0,1000,dx)
y = np.arange(0,1000,dy)
z = np.arange(0,200,dz)

blocks = [
    (i,j,k)
    for i in x
    for j in y
    for k in z
]

blockmodel = pd.DataFrame(
    blocks,
    columns=["X","Y","Z"]
)

st.session_state["blockmodel"] = blockmodel

st.session_state["block_volume"] = (
    dx*dy*dz
)