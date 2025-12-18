import streamlit as st
import joblib

st.title("Iris Flower Classifier ")
sepal_length=st.number_input(label="Sepal Length",min_value=0.0,max_value=10.0)
sepal_width=st.number_input(label="Sepal width",min_value=0.0,max_value=10.0)
petal_length=st.number_input(label="Petal Length",min_value=0.0,max_value=10.0)
petal_width=st.number_input(label="Petal width",min_value=0.0,max_value=10.0)
if st.button("Predict"):
    prediction=model.predict(sample)[0]
    st.success(f"Predicted species:")