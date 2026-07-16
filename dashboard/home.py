import streamlit as st
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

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