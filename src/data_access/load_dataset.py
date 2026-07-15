import pandas as pd
from sqlalchemy import text

from database.db_config import engine
from .maintenance_dataset import MAINTENANCE_DATASET_QUERY


def load_maintenance_dataset():
    return pd.read_sql(
        text(MAINTENANCE_DATASET_QUERY),
        engine
    )