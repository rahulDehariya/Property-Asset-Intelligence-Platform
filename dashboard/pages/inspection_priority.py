import streamlit as st
import pandas as pd
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from modules.inspection.inference import (
    predict_inspection
)

st.title("📋 Inspection Priority Scoring")

property_type = st.selectbox(
    "Property Type",
    [
        "Office",
        "School",
        "Hospital",
        "Warehouse",
        "Residential",
    ]
)

floors = st.number_input(
    "Floors",
    1,
    30,
    3,
)

total_area = st.number_input(
    "Total Area",
    value=12000.0,
)

maintenance_jobs = st.slider(
    "Maintenance Jobs",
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
    75,
)

total_issues = st.number_input(
    "Total Issues",
    value=10,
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
if st.button("Generate Inspection Priority"):

    building = pd.DataFrame({
        "property_type":[property_type],
        "floors":[floors],
        "total_area":[total_area],
        "maintenance_jobs":[maintenance_jobs],
        "maintenance_cost":[maintenance_cost],
        "avg_condition_score":[avg_condition_score],
        "total_issues":[total_issues],
        "complaint_count":[complaint_count],
        "incident_count":[incident_count],
        "building_age":[building_age]
    })

    score, priority = predict_inspection(
        building
    )
    st.metric(
    "Inspection Score",
    score
)

    if "Critical" in priority:
        st.error(priority)

    elif "High" in priority:
        st.warning(priority)

    elif "Medium" in priority:
        st.info(priority)

    else:
        st.success(priority)