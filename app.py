import streamlit as st
import pickle
import numpy as np

# Load model
with open("house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🏠 House Price Prediction")

st.write("Enter house details below")

bedrooms = st.number_input("Bedrooms", 1, 10, 3)
bathrooms = st.number_input("Bathrooms", 1, 10, 2)
sqft_living = st.number_input("Living Area (sqft)", 500, 10000, 1500)

if st.button("Predict Price"):
    features = np.array([[bedrooms, bathrooms, sqft_living]])
    prediction = model.predict(features)

    st.success(
        f"Estimated House Price: ${prediction[0]:,.2f}"
    )