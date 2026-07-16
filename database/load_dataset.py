import pandas as pd

from config.settings import USE_DATABASE, DATA_DIR

if USE_DATABASE:
    from config.db_config import engine
    from sqlalchemy import text


def load_maintenance_dataset():

    if USE_DATABASE:
        return pd.read_sql(
            text(MAINTENANCE_DATASET_QUERY),
            engine,
        )

    return pd.read_csv(
        DATA_DIR / "maintenance_job.csv"
    )