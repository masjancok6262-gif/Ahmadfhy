import streamlit as st
import plotly.express as px
import pandas as pd

st.title("05 Statistics")

# ==========================
# CHECK DATA
# ==========================

if "dh_data" not in st.session_state:

    st.warning(
        "Run Desurvey first"
    )

    st.stop()

if "grade_col" not in st.session_state:

    st.warning(
        "Grade column belum dipilih"
    )

    st.stop()

# ==========================
# LOAD DATA
# ==========================

dh = st.session_state["dh_data"]

grade_col = st.session_state["grade_col"]

# ==========================
# BASIC STATS
# ==========================

st.subheader("Descriptive Statistics")

st.dataframe(
    dh[[grade_col]].describe()
)

# ==========================
# HISTOGRAM
# ==========================

bins = st.slider(
    "Histogram Bins",
    5,
    100,
    30
)

fig = px.histogram(
    dh,
    x=grade_col,
    nbins=bins,
    title=f"{grade_col} Histogram"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================
# BOXPLOT
# ==========================

fig2 = px.box(
    dh,
    y=grade_col,
    title=f"{grade_col} Boxplot"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ==========================
# CV
# ==========================

mean_grade = dh[grade_col].mean()

std_grade = dh[grade_col].std()

if mean_grade != 0:

    cv = std_grade / mean_grade

    st.metric(
        "Coefficient of Variation",
        round(cv,3)
    )

# ==========================
# STORE
# ==========================

st.session_state["statistics"] = {
    "mean": mean_grade,
    "std": std_grade
}