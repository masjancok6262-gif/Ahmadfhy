import streamlit as st
import pandas as pd

st.title("01 Data Import")

# ======================
# COLLAR
# ======================

collar_file = st.file_uploader(
    "Collar CSV",
    type="csv"
)

if collar_file is not None:

    collar = pd.read_csv(collar_file)

    st.session_state["collar"] = collar

    st.subheader("Collar Column Mapping")

    holeid_col = st.selectbox(
        "Collar Hole ID",
        collar.columns,
        key="collar_holeid"
    )

    x_col = st.selectbox(
        "Collar X",
        collar.columns,
        key="collar_x"
    )

    y_col = st.selectbox(
        "Collar Y",
        collar.columns,
        key="collar_y"
    )

    z_col = st.selectbox(
        "Collar RL/Z",
        collar.columns,
        key="collar_z"
    )

    st.session_state["collar_cols"] = {
        "holeid": holeid_col,
        "x": x_col,
        "y": y_col,
        "z": z_col
    }

    st.success("Collar loaded")

    st.dataframe(collar.head())

# ======================
# SURVEY
# ======================

survey_file = st.file_uploader(
    "Survey CSV",
    type="csv"
)

if survey_file is not None:

    survey = pd.read_csv(survey_file)

    st.session_state["survey"] = survey

    st.success("Survey loaded")

    st.dataframe(survey.head())

# ======================
# ASSAY
# ======================

assay_file = st.file_uploader(
    "Assay CSV",
    type="csv"
)

if assay_file is not None:

    assay = pd.read_csv(assay_file)

    st.session_state["assay"] = assay

    st.subheader("Assay Column Mapping")

    holeid_assay = st.selectbox(
        "Assay Hole ID",
        assay.columns,
        key="assay_holeid"
    )

    from_col = st.selectbox(
        "FROM",
        assay.columns,
        key="assay_from"
    )

    to_col = st.selectbox(
        "TO",
        assay.columns,
        key="assay_to"
    )

    st.session_state["assay_cols"] = {
        "holeid": holeid_assay,
        "from": from_col,
        "to": to_col
    }

    numeric_cols = assay.select_dtypes(
        include=["number"]
    ).columns.tolist()

    exclude_cols = [
        from_col,
        to_col
    ]

    grade_candidates = [
        c for c in numeric_cols
        if c not in exclude_cols
    ]

    if len(grade_candidates) > 0:

        grade_col = st.selectbox(
            "Grade Variable",
            grade_candidates,
            key="grade_variable"
        )

        st.session_state["grade_col"] = grade_col

        st.success(
            f"Grade selected: {grade_col}"
        )

    st.dataframe(assay.head())

# ======================
# DENSITY
# ======================

density_file = st.file_uploader(
    "Density CSV",
    type="csv"
)

if density_file is not None:

    density = pd.read_csv(density_file)

    st.session_state["density"] = density

    st.success("Density loaded")

    st.dataframe(density.head())

# ======================
# STATUS
# ======================

st.divider()

required = [
    "collar",
    "survey",
    "assay"
]

missing = [
    x for x in required
    if x not in st.session_state
]

if missing:

    st.warning(
        f"Belum upload: {', '.join(missing)}"
    )

else:

    st.success(
        "Semua data utama berhasil diupload."
    )