from sqlalchemy import text
import pandas as pd

from config.db_config import engine
from modules.dashboard.dashboard_dataset import DASHBOARD_DATASET_QUERY

df = pd.read_sql(
    text(DASHBOARD_DATASET_QUERY),
    engine,
)