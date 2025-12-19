import streamlit as st
import joblib
import numpy as np

# Load the saved model
model = joblib.load('25RP19784].pkl')

st.title("🌱 Crop Yield Predictor")
st.write("Enter the temperature to predict the estimated crop yield.")

temp_input = st.number_input("Temperature Value:", value=25.0)

if st.button("Predict"):
    prediction = model.predict(np.array([[temp_input]]))
    st.success(f"The estimated crop yield is: {prediction[0]:.2f}")