import streamlit as st
from pathlib import Path
import sys
from modules.dashboard.dashboard_dataset import (
    load_dashboard_dataset,
)

from modules.dashboard.dashboard_metrics import (
    calculate_dashboard_metrics,
)

from modules.dashboard.dashboard_charts import (
    property_type_distribution,
    maintenance_cost_by_site,
    inspection_score_distribution,
    top_risk_buildings,
)
df = load_dashboard_dataset()

metrics = calculate_dashboard_metrics(df)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

st.title("🏢 Property Asset Intelligence Platform")

st.metric(
    "Portfolio Health Score",
    f"{metrics['portfolio_health_score']:.2f}"
)
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Buildings",
    metrics["total_buildings"]
)

col2.metric(
    "Maintenance Jobs",
    metrics["total_maintenance_jobs"]
)

col3.metric(
    "Maintenance Cost",
    f"${metrics['total_maintenance_cost']:,.0f}"
)

col4.metric(
    "Inspection Score",
    metrics["average_inspection_score"]
)
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        property_type_distribution(df),
        use_container_width=True,
    )

with col2:
    st.plotly_chart(
        maintenance_cost_by_site(df),
        use_container_width=True,
    )

st.plotly_chart(
    inspection_score_distribution(df),
    use_container_width=True,
)

st.plotly_chart(
    top_risk_buildings(df),
    use_container_width=True,
)

st.set_page_config(
    page_title="Property Asset Intelligence Platform",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Property Asset Intelligence Platform")

st.markdown("""
Welcome to the **Property Asset Intelligence Platform**.

### Available Modules

- 🔧 Maintenance Prediction
- 📋 Inspection Priority Scoring

Select a module from the sidebar.
""")