import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image

st.set_page_config(page_title="🏠 House Price Prediction (India)", layout="centered")

# Load model
model = joblib.load("../models/house_price_model.joblib")

st.title("🏠 House Price Prediction (in Indian Rupees)")
st.markdown("### Enter housing details below to estimate the house price (₹).")

# Input form
col1, col2 = st.columns(2)
with col1:
    MedInc = st.number_input("Median Income (in ₹10,000)", value=3.0, min_value=0.0)
    HouseAge = st.number_input("House Age (in years)", value=20.0)
    AveRooms = st.number_input("Average Rooms per House", value=5.0)
    AveBedrms = st.number_input("Average Bedrooms per House", value=1.0)
with col2:
    Population = st.number_input("Population", value=1000)
    AveOccup = st.number_input("Average Occupancy", value=3.0)
    Latitude = st.number_input("Latitude", value=34.0)
    Longitude = st.number_input("Longitude", value=-118.0)

# Prediction
if st.button("🔍 Predict House Price"):
    input_data = pd.DataFrame([[MedInc, HouseAge, AveRooms, AveBedrms,
                                Population, AveOccup, Latitude, Longitude]],
                              columns=["MedInc", "HouseAge", "AveRooms", "AveBedrms",
                                       "Population", "AveOccup", "Latitude", "Longitude"])
    prediction = model.predict(input_data)[0]
    st.success(f"🏡 **Estimated House Price: ₹{prediction:,.0f}**")

    # Visualization: display feature importance
    st.markdown("### 📊 Feature Importance Visualization")
    try:
        img = Image.open("../models/feature_importance.png")
        st.image(img, caption="Feature Importance (how much each factor affects price)")
    except:
        st.info("Run 'train_model.py' first to generate the feature importance graph.")

# Add footer
st.markdown("---")
st.caption("Developed by MCA Student | Mini Project | Data Science Application")
