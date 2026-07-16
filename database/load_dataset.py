
from modules.maintenance.dataset import MAINTENANCE_DATASET_QUERY
from pathlib import Path
import pandas as pd
from sqlalchemy import text

from config.db_config import engine


DATA_DIR = Path("data")

def load_dashboard_dataset():

    if engine is not None:
        return pd.read_sql(
            text(MAINTENANCE_DATASET_QUERY),
            engine,
        )

    return pd.read_csv(
        DATA_DIR / "maintenance_job.csv"
    )