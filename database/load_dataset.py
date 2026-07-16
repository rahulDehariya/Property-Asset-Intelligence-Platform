import pandas as pd
from sqlalchemy import text

from config.db_config import engine
from modules.maintenance.dataset import MAINTENANCE_DATASET_QUERY


def load_maintenance_dataset():
    return pd.read_sql(
        text(MAINTENANCE_DATASET_QUERY),
        engine
    )