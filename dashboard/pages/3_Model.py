import streamlit as st
import pandas as pd
import json
import matplotlib.pyplot as plt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # dashboard/
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from components.layout import enervision_setup

enervision_setup("EnerVision | Models")

st.subheader("Multilayer Perceptron (MLP)")

st.write("""
The MLP model is used as the main deep learning approach
to classify energy consumption behavior.
""")

st.markdown("### Model Characteristics")
st.markdown("""
- Type: Binary Classification
- Output: Waste / No Waste
- Activation: ReLU, Sigmoid
- Optimizer: Adam
""")

st.markdown("### Why MLP?")
st.write("""
MLP is effective in capturing non-linear relationships
between energy consumption, weather, and building features.
""")

