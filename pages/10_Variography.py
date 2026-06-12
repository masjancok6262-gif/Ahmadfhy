import streamlit as st
import matplotlib.pyplot as plt

from skgstat import Variogram

st.title("10 Variography")

if "composite" not in st.session_state:

    st.warning(
        "Run Compositing first"
    )

    st.stop()

comp = st.session_state["composite"]

coords = comp[
    ["X","Y"]
].values

values = comp[
    "GRADE_TC"
].values

V = Variogram(
    coords,
    values,
    n_lags=20,
    model="spherical"
)

fig = V.plot()

st.pyplot(fig)

st.session_state["variogram"] = V

st.success(
    "Variogram generated"
)