import streamlit as st

from predict import predict


st.set_page_config(page_title="Iris species predictor", page_icon="🌷")
st.title("Iris species predictor (changed)")
st.write(
    "Enter one flower’s measurements in centimeters, then select **Predict** "
    "to identify its species."
)

with st.form("measurements"):
    sepal, petal = st.columns(2)
    with sepal:
        st.subheader("Sepal")
        sepal_length = st.number_input(
            "Sepal length (cm)", min_value=0.01, value=5.1, step=0.1
        )
        sepal_width = st.number_input(
            "Sepal width (cm)", min_value=0.01, value=3.5, step=0.1
        )
    with petal:
        st.subheader("Petal")
        petal_length = st.number_input(
            "Petal length (cm)", min_value=0.01, value=1.4, step=0.1
        )
        petal_width = st.number_input(
            "Petal width (cm)", min_value=0.01, value=0.2, step=0.1
        )

    if st.form_submit_button("Predict", type="primary"):
        features = [sepal_length, sepal_width, petal_length, petal_width]
        if None in features:
            st.warning("Enter all four measurements to predict a species.")
        else:
            species = predict(features)
            st.success(f"Predicted species: **{species}**")
            st.caption(
                f"Sepal {sepal_length:g} × {sepal_width:g} cm · "
                f"Petal {petal_length:g} × {petal_width:g} cm"
            )
