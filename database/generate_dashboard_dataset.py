import pandas as pd

from config.db_config import engine
from modules.dashboard.dashboard_dataset import DASHBOARD_DATASET_QUERY

df = pd.read_sql(
    DASHBOARD_DATASET_QUERY,
    con=engine,
)

print(df.head())
print(df.shape)

df.to_csv(
    "data/dashboard_dataset.csv",
    index=False,
)

print("dashboard_dataset.csv exported successfully!")