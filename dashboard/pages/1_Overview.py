import streamlit as st
import pandas as pd
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from components.layout import enervision_setup

st.title("System Overview")

st.write("""
This system focuses on predicting and optimizing energy consumption in buildings.
It uses historical consumption data, weather conditions, and building metadata
to detect abnormal energy usage patterns.
""")

st.markdown("### Key Features")
st.markdown("""
- Deep Learning using MLP
- Binary Classification (Waste / No Waste)
- Real-time Predictions
- Data-driven Recommendations
""")

st.markdown("### Dataset")
st.write("""
The dataset is provided by Schneider Electric and includes:
- Historical energy consumption
- Weather data
- Building metadata
- Public holidays
""")

enervision_setup("EnerVision | Dataset Overview")

st.title("📊 Dataset Overview")

@st.cache_data
def load_data():
    data_path = ROOT / "data" / "power-laws-forecasting-energy-consumption-training-data.csv"
    return pd.read_csv(data_path, sep=";")

df = load_data()

st.markdown(
    "<div class='enervision-card'>This page summarizes the dataset, features, and preprocessing steps used by EnerVision.</div>",
    unsafe_allow_html=True
)

# --- KPI cards ---
col1, col2, col3 = st.columns(3)

col1.markdown(
    f"<div class='enervision-card'>"
    f"<div class='enervision-metric-label'>Total Samples</div>"
    f"<div class='enervision-metric-value'>{len(df):,}</div>"
    f"</div>",
    unsafe_allow_html=True
)

col2.markdown(
    f"<div class='enervision-card'>"
    f"<div class='enervision-metric-label'>Features</div>"
    f"<div class='enervision-metric-value'>{len(df.columns)}</div>"
    f"</div>",
    unsafe_allow_html=True
)

time_range = f"{df['timestamp'].min()} → {df['timestamp'].max()}" if 'timestamp' in df.columns else "N/A"
col3.markdown(
    f"<div class='enervision-card'>"
    f"<div class='enervision-metric-label'>Time Range</div>"
    f"<div class='enervision-metric-value'>{time_range}</div>"
    f"</div>",
    unsafe_allow_html=True
)

st.subheader("Sample Rows")
st.dataframe(df.head())

st.subheader("Feature Descriptions (example)")
st.markdown("""
- `timestamp` – time of measurement  
- `occupancy` – 0/1 indicator of classroom presence  
- `light_on` – actual light state (label for classification)  
- `energy_kwh` – lighting energy consumption (for regression)  
- `temperature`, `humidity` – environmental conditions  
""")

st.subheader("Preprocessing Summary")
st.markdown(
    "<div class='enervision-card'>"
    "• Missing value handling<br/>"
    "• Outlier filtering<br/>"
    "• Scaling numeric features<br/>"
    "• Encoding labels for classification<br/>"
    "• Time-series resampling / alignment<br/>"
    "• Train / validation / test split<br/>"
    "</div>",
    unsafe_allow_html=True
)
