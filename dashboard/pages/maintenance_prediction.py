import streamlit as st
import joblib
import pandas as pd
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from modules.maintenance.inference import predict_maintenance

st.set_page_config(
    page_title="Property Asset Intelligence Platform",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Property Asset Intelligence Platform")

st.subheader("Maintenance Prediction")
@st.cache_resource
def load_model():
    return joblib.load("models/maintenance_model.pkl")

pipeline = load_model()

property_type = st.selectbox(
    "Property Type",
    [
        "Office",
        "School",
        "Hospital",
        "Warehouse",
        "Residential",
    ],
)

floors = st.number_input(
    "Floors",
    min_value=1,
    max_value=30,
    value=3,
)

total_area = st.number_input(
    "Total Area",
    value=10000.0,
)

maintenance_jobs = st.slider(
    "Previous Maintenance Jobs",
    0,
    20,
    5,
)

maintenance_cost = st.number_input(
    "Maintenance Cost",
    value=50000.0,
)

avg_condition_score = st.slider(
    "Condition Score",
    0,
    100,
    70,
)

total_issues = st.number_input(
    "Total Issues",
    value=5,
)

complaint_count = st.slider(
    "Complaint Count",
    0,
    100,
    10,
)

incident_count = st.slider(
    "Incident Count",
    0,
    20,
    2,
)

building_age = st.slider(
    "Building Age",
    1,
    80,
    20,
)

if st.button("Predict Maintenance Risk"):

    new_building = pd.DataFrame(
        {
            "property_type": [property_type],
            "floors": [floors],
            "total_area": [total_area],
            "maintenance_jobs": [maintenance_jobs],
            "maintenance_cost": [maintenance_cost],
            "avg_condition_score": [avg_condition_score],
            "total_issues": [total_issues],
            "complaint_count": [complaint_count],
            "incident_count": [incident_count],
            "building_age": [building_age],
        }
    )

    prediction, probability = predict_maintenance(new_building)
    
    if prediction == 1:
        st.error("⚠️ Maintenance Required")
    else:
         st.success("✅ No Maintenance Required")

    st.metric(
        "Maintenance Risk",
        f"{probability:.2%}",
    )
