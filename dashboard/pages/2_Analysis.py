import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # dashboard/
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from components.layout import enervision_setup

enervision_setup("EnerVision | Analysis")
st.title("Model Analysis")

# Hide "app" page from sidebar
st.markdown("""
<style>
section[data-testid="stSidebar"] ul li:first-child {
    display: none;
}
</style>
""", unsafe_allow_html=True)


st.subheader("Classification Performance")

st.write("""
- Accuracy: 90.45%
- Precision (Waste): 0.85
- Recall (Waste): 0.82
- F1-Score (Waste): 0.83
""")

st.markdown("### Interpretation")
st.write("""
The model demonstrates strong performance in detecting
energy waste cases despite data imbalance.
""")

st.markdown("### Dataset Distribution")
st.write("""
- No Waste: 55,837 samples
- Waste: 22,398 samples
""")
