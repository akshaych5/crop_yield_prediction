import streamlit as st
import pandas as pd
import pickle

with open('C:\\cyp\\rf_model.pkl', 'rb') as f:
    rf_model = pickle.load(f)

with open('C:\\cyp\\xgb_model.pkl', 'rb') as f:
    xgb_model = pickle.load(f)

with open('C:\\cyp\\le_area.pkl', 'rb') as f:
    le_area = pickle.load(f)

with open('C:\\cyp\\le_item.pkl', 'rb') as f:
    le_item = pickle.load(f)

st.title("Crop Yield Prediction App")
st.write("Enter the details below to predict crop yield")

area = st.selectbox("Select Country", le_area.classes_)
item = st.selectbox("Select Crop", le_item.classes_)
year = st.slider("Select Year", 1990, 2030, 2025)
rainfall = st.number_input("Average Rainfall (mm/year)", value=1083.0)
pesticides = st.number_input("Pesticides (tonnes)", value=121.0)
temp = st.number_input("Average Temperature (C)", value=25.0)

if st.button("Predict Yield"):
    input_data = pd.DataFrame({
        'Area': le_area.transform([area]),
        'Item': le_item.transform([item]),
        'Year': [year],
        'average_rain_fall_mm_per_year': [rainfall],
        'pesticides_tonnes': [pesticides],
        'avg_temp': [temp]
    })
    rf_result = rf_model.predict(input_data)[0]
    xgb_result = xgb_model.predict(input_data)[0]
    avg_result = (rf_result + xgb_result) / 2
    st.success(f"Predicted Crop Yield: {avg_result:.2f} hg/ha")