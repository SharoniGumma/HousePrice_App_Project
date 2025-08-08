import streamlit as st
import pickle
import numpy as np

st.title("🏡 House Price Prediction App")

area = st.number_input("Area (sqft)", min_value=500, step=50)
bedrooms = st.slider("Bedrooms" , 1, 5, 3)
location = st.selectbox("Location", ["Urban", "Suburban"])
location_encoded = 1 if location == "Urban" else 0

input_data = np.array([[area, bedrooms, location_encoded]])

if st.button("Predict"):
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    prediction = model.predict(input_data)
    st.success(f"Predicted House Price: ₹{prediction[0]:,.2f}")
