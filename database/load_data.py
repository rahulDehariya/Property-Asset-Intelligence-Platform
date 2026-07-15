from pathlib import Path

import pandas as pd

from config.db_config import engine

DATA_DIR = Path("database/data")

TABLES = [
    "room_status",
    "tenancy_status",
    "maintenance_status",
    "contract_status",
    "user_account",
    "site",
    "contract",
    "building",
    "room",
    "inspection",
    "maintenance_job",
    "tenancy",
    "payment",
    "complaint",
    "cleaning_schedule",
    "incident",
]


def load_table(table_name: str):

    file_path = DATA_DIR / f"{table_name}.csv"

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False,
    )

    print(f"Loaded {table_name}")


def main():

    for table in TABLES:
        load_table(table)

    print("\n Database loaded successfully.")


if __name__ == "__main__":
    main()