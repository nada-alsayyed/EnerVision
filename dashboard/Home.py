import streamlit as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # dashboard/
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from components.layout import enervision_setup

enervision_setup("EnerVision | Home")

st.title("EnerVision - Deep Learning–Based Energy Monitoring")
# =====================================================
# Project Overview
# =====================================================
st.subheader("Project Overview")
st.write("""
The rapid growth in energy consumption within large buildings has created
a strong need for intelligent systems capable of identifying inefficient
energy usage patterns. EnerVision addresses this challenge by leveraging
machine learning techniques to detect potential energy waste and provide
actionable optimization recommendations.
""")

st.markdown("""
EnerVision is a **deep learning–powered energy monitoring and optimization system** for buildings.

It combines:
- **Time-series forecasting** of energy consumption  
- **Classification** to detect high energy consumption
- **IoT-style simulation** of sensors and actuators  
- **Actionable recommendations** through an interactive dashboard  
""")

st.markdown("### Core Capabilities")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        "<div class='enervision-card'>📈 <b>Forecasting</b><br/>Predict future energy at hourly or daily resolution.</div>",
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        "<div class='enervision-card'>🧠 <b>Classification</b><br/>Detect when energy consumption is considered wasteful or not.</div>",
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        "<div class='enervision-card'>💡 <b>Recommendation</b><br/>Provide recommendations to reduce energy consumption.</div>",
        unsafe_allow_html=True
    )

# =====================================================
# System Objectives
# =====================================================
st.subheader("System Objectives")
st.markdown("""
- Predict abnormal energy consumption patterns  
- Detect potential energy waste situations  
- Support decision-making through intelligent analytics  
- Improve overall energy efficiency in buildings  
""")

# =====================================================
# Key Features
# =====================================================
st.subheader("Key Features")
st.markdown("""
- MLP-based Energy Waste Classification  
- Hybrid Decision Strategy (ML + Rule-based)  
- Interactive Dashboard Interface  
- Real-time Prediction and Recommendations  
""")

st.markdown("---")
st.markdown(
    "Use the **sidebar** to navigate to: "
    "**Overview**, **Analysis**, **Model**, and **Predictions**."
)
