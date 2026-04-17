import streamlit as st
import pandas as pd
import numpy as np
import joblib

# 1. Load Model and Column List
# model_columns should be the list you provided: ['car_age', 'kms_run', ...]
model = joblib.load("car_price_model.pkl")
model_columns = joblib.load("car_columns.pkl")  

st.set_page_config(page_title="Used Car Prediction", page_icon="🚗", layout="wide")

st.title("🚗 Used Car Price Predictor")
st.markdown("---")

# 2. Layout for User Inputs
col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox("Select Brand", ["Ford","Honda","Hyundai","Mahindra","Maruti","Renault","Skoda","Tata","Toyota","Volkswagen"])
    fuel = st.selectbox("Fuel Type", ["Petrol","Electric","Petrol & CNG","Petrol & LPG"])
    transmission = st.radio("Transmission", ["Manual","Automatic"], horizontal=True)

with col2:
    age = st.number_input("Car Age (Years)", min_value=0, max_value=30, value=5)
    kms = st.number_input("Kilometres Driven", min_value=0, value=10000, step=1000)
    ori_price = st.number_input("Original Price (Full Value)", min_value=10000, value=5000000, step=10000)
    owners = st.slider("Number of Previous Owners", 0, 6, 1)

st.markdown("---")

# 3. Prediction Logic
if st.button("🔍 Calculate Estimated Resale Value"):
    try:
        # Initialize a DataFrame with zeros for all 19 features
        input_df = pd.DataFrame(np.zeros((1, len(model_columns))), columns=model_columns)

        # Fill Numerical Columns
        input_df['car_age'] = age
        input_df['kms_run'] = kms
        input_df['total_owners'] = owners
        input_df['original_price'] = ori_price

        # Fill Categorical Columns (One-Hot Encoding Logic)
        # Fuel logic (formatting to match your pkl names)
        fuel_key = f"fuel_type_{fuel.lower()}"
        if fuel_key in input_df.columns:
            input_df[fuel_key] = 1

        # Transmission logic
        if transmission == "Manual" and 'transmission_manual' in input_df.columns:
            input_df['transmission_manual'] = 1

        # Brand logic
        brand_key = f"make_{brand.lower()}"
        if brand_key in input_df.columns:
            input_df[brand_key] = 1

        # 4. Final Prediction
        prediction = model.predict(input_df)
        
        # Display Result
        st.success(f"### Estimated Resale Price: ₹{int(prediction[0]):,}")
        
    except Exception as e:
        st.error(f"An error occurred during prediction: {e}")