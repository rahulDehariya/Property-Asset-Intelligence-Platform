from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

st.set_page_config(
    page_title="Property Asset Intelligence Platform",
    page_icon="🏢",
    layout="wide",
)

from modules.dashboard.dashboard_dataset import load_dashboard_dataset
from modules.dashboard.dashboard_metrics import calculate_dashboard_metrics
from modules.dashboard.dashboard_charts import (
    property_type_distribution,
    maintenance_cost_by_site,
    inspection_score_distribution,
    top_risk_buildings,
)

st.set_page_config(layout="wide")

st.title("Dashboard Test")

df = load_dashboard_dataset()

st.write("Dataset Loaded")

st.write(df.shape)

st.dataframe(df.head())

metrics = calculate_dashboard_metrics(df)

col1, col2, col3 = st.columns(3)

col1.metric(
    "🏢 Total Buildings",
    f"{metrics['total_buildings']:,}"
)

col2.metric(
    "🔧 Maintenance Jobs",
    f"{int(metrics['total_maintenance_jobs']):,}"
)

col3.metric(
    "💰 Maintenance Cost",
    f"${metrics['total_maintenance_cost']:,.0f}"
)

st.plotly_chart(
    property_type_distribution(df),
    use_container_width=True,
)