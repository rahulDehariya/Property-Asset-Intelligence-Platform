from pathlib import Path

import pandas as pd
from sqlalchemy import text

from config.db_config import engine
from modules.maintenance.dataset import MAINTENANCE_DATASET_QUERY

DATA_DIR = Path("data")


def load_maintenance_dataset() -> pd.DataFrame:
    """Load the point-in-time maintenance ML dataset from PostgreSQL or CSV."""
    if engine is not None:
        return pd.read_sql(text(MAINTENANCE_DATASET_QUERY), engine)

    return pd.read_csv(
        DATA_DIR / "maintenance_ml_dataset.csv",
        parse_dates=["snapshot_date"],
    )


def load_dashboard_dataset() -> pd.DataFrame:
    """Backward-compatible alias used by older dashboard code."""
    return load_maintenance_dataset()
