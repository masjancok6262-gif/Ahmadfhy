import streamlit as st

from sklearn.neighbors import KNeighborsRegressor

st.title("13 Estimation")

required = [
    "composite",
    "blockmodel"
]

missing = [
    x
    for x in required
    if x not in st.session_state
]

if missing:

    st.warning(
        f"Missing data: {missing}"
    )

    st.stop()

comp = st.session_state["composite"]

block = st.session_state["blockmodel"]

model = KNeighborsRegressor(
    n_neighbors=8,
    weights="distance"
)

model.fit(
    comp[
        ["X","Y"]
    ],
    comp[
        "GRADE_TC"
    ]
)

block["EST"] = model.predict(
    block[
        ["X","Y"]
    ]
)

block["VAR"] = 0.5

st.session_state["blockmodel"] = block

st.success(
    "Estimation completed"
)

st.dataframe(
    block.head()
)