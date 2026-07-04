import streamlit as st

st.title("Energy Optimization Recommendations")

st.write("""
Recommendations are generated based on the
energy waste classification result.
""")

waste = st.selectbox(
    "Energy Waste Detected?",
    ["Yes", "No"]
)

if waste == "Yes":
    st.error("⚠️ Energy Waste Detected")
    st.markdown("""
    ### Recommended Actions
    - Reduce HVAC usage during peak hours
    - Optimize temperature set-points
    - Inspect insulation quality
    - Avoid energy usage during non-working hours
    """)
else:
    st.success("✅ Energy Usage is Optimal")
    st.markdown("""
    ### Status
    - Current energy consumption is within normal range
    - No immediate action required
    """)
