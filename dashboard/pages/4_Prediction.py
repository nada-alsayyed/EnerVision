import streamlit as st
from pathlib import Path
import pandas as pd
import joblib
from tensorflow.keras.models import load_model
from components.layout import enervision_setup

enervision_setup("EnerVision | Prediction")
# =====================================================
# Page Configuration
# =====================================================
st.set_page_config(
    page_title="Energy Waste Prediction",
    layout="wide"
)

st.title("Energy Waste Prediction")
st.write(
    "This page predicts whether the current energy consumption pattern "
    "indicates energy waste using a hybrid decision strategy."
)

# =====================================================
# Load Model & Scaler
# =====================================================

# Project root = Graduation Project/
PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "models" / "mlp_energy_waste_model.h5"
SCALER_PATH = PROJECT_ROOT / "models" / "scaler.pkl"

@st.cache_resource
def load_resources():
    if not MODEL_PATH.exists():
        st.error(f"Model file not found:\n{MODEL_PATH}")
        st.stop()

    if not SCALER_PATH.exists():
        st.error(f"Scaler file not found:\n{SCALER_PATH}")
        st.stop()

    model = load_model(str(MODEL_PATH))
    scaler = joblib.load(str(SCALER_PATH))
    return model, scaler

model, scaler = load_resources()


# =====================================================
# Input Section
# =====================================================
st.subheader("📥 Input Building Parameters")

col1, col2, col3 = st.columns(3)

with col1:
    temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 30.0)
    surface = st.number_input("Building Surface Area (m²)", 500, 5000, 1500)
    base_temp = st.number_input("Base Temperature", 10, 30, 18)
    sampling = st.number_input("Sampling Interval (minutes)", 15, 120, 60)

with col2:
    is_holiday = st.selectbox("Is Holiday?", [0, 1])
    hour = st.slider("Hour of Day", 0, 23, 14)
    day = st.slider("Day of Month", 1, 31, 15)
    month = st.slider("Month", 1, 12, 7)

with col3:
    day_of_week = st.slider("Day of Week (0 = Monday)", 0, 6, 2)
    is_weekend = st.selectbox("Is Weekend?", [0, 1])
    prev_consumption = st.number_input(
        "Previous Consumption", 10000, 80000, 42000
    )
    rolling_mean_24 = st.number_input(
        "24h Rolling Mean Consumption", 10000, 80000, 35000
    )

# =====================================================
# Prediction Logic
# =====================================================
if st.button("Predict Energy Waste"):

    input_data = pd.DataFrame([{
        "Temperature": temperature,
        "Surface": surface,
        "BaseTemperature": base_temp,
        "Sampling": sampling,
        "IsHoliday": is_holiday,
        "Hour": hour,
        "Day": day,
        "Month": month,
        "DayOfWeek": day_of_week,
        "IsWeekend": is_weekend,
        "Prev_Consumption": prev_consumption,
        "Rolling_Mean_24": rolling_mean_24
    }])

    scaled_input = scaler.transform(input_data)

    # MLP prediction (used internally only)
    prob = model.predict(scaled_input)[0][0]

    # Interpretable confidence
    confidence = max(prob, 1 - prob)

    # Rule-based indicator
    ratio = prev_consumption / rolling_mean_24

    st.markdown("---")
    st.subheader("📊 Prediction Results")

    colA, colB = st.columns(2)

    with colA:
        st.metric("Model Confidence", f"{confidence:.5f}")

    with colB:
        st.metric("Consumption Ratio", f"{ratio:.2f}")

    st.markdown("---")

    # Final Hybrid Decision
    if prob > 0.5 or ratio >= 1.2:
        st.error("⚠️ Energy Waste Detected")

        st.markdown("""
        ### 🔧 Recommended Actions
        - Reduce HVAC usage during peak hours  
        - Optimize temperature set-points  
        - Turn off unused equipment  
        - Review energy usage policies  
        """)
    else:
        st.success("✅ Energy Consumption is Normal")

        st.markdown("""
        ### ✅ System Status
        - Energy usage is within expected range  
        - No optimization required at this time  
        """)

st.caption(
    "Decision is based on a hybrid approach combining deep learning "
    "classification confidence with rule-based validation."
)
