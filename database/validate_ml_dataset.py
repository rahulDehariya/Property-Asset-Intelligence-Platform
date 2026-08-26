"""Validation checks for the point-in-time-correct maintenance dataset."""

from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

TARGET = "maintenance_required"
REQUIRED_COLUMNS = {
    "building_id",
    "snapshot_date",
    TARGET,
    "maintenance_jobs_180d",
    "maintenance_cost_180d",
    "inspections_180d",
    "complaints_180d",
}


def validate(path: Path = DATA_DIR / "maintenance_ml_dataset.csv") -> None:
    df = pd.read_csv(path, parse_dates=["snapshot_date"])
    maintenance = pd.read_csv(
        DATA_DIR / "maintenance_job.csv",
        parse_dates=["job_date"],
    )

    missing = REQUIRED_COLUMNS - set(df.columns)
    assert not missing, f"Missing columns: {sorted(missing)}"

    assert not df[["building_id", "snapshot_date"]].duplicated().any(), (
        "Duplicate building/snapshot rows detected."
    )
    assert set(df[TARGET].unique()).issubset({0, 1}), "Target must be binary."

    # Verify every target directly against the source maintenance events.
    for snapshot_date, snapshot_df in df.groupby("snapshot_date", sort=False):
        next_snapshot = snapshot_date + pd.offsets.MonthBegin(1)
        future = maintenance[
            (maintenance["job_date"] > snapshot_date)
            & (maintenance["job_date"] <= next_snapshot)
        ]
        expected = snapshot_df["building_id"].isin(future["building_id"])
        actual = snapshot_df[TARGET].eq(1)
        assert expected.equals(actual), (
            f"Target mismatch for snapshot {snapshot_date.date()}"
        )

    # Basic temporal sanity checks.
    assert df["snapshot_date"].min() >= (
        min(maintenance["job_date"]) + pd.Timedelta(days=180)
    ).replace(day=1), "Snapshots start before the history window is available."
    assert df["snapshot_date"].max() <= (
        max(maintenance["job_date"]) - pd.offsets.MonthBegin(1)
    ).replace(day=1), "Snapshots extend beyond the complete target window."

    print("Dataset validation PASSED")
    print(f"Rows: {len(df):,}")
    print(f"Buildings: {df['building_id'].nunique():,}")
    print(f"Snapshots: {df['snapshot_date'].nunique():,}")
    print(f"Positive rate: {df[TARGET].mean():.2%}")
    print(f"Date range: {df['snapshot_date'].min().date()} → {df['snapshot_date'].max().date()}")


if __name__ == "__main__":
    validate()
