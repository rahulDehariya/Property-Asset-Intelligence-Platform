from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


def _load(name: str, parse_dates=None) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / name, parse_dates=parse_dates)


def build_maintenance_ml_dataset(
    history_days: int = 180,
    snapshot_frequency: str = "MS",
) -> pd.DataFrame:
    """
    Build a point-in-time-correct maintenance prediction dataset.

    Each row represents one building at one monthly snapshot date.
    Features use only information available on or before snapshot_date.
    The target is a simple maintenance-required YES/NO outcome based on
    whether a maintenance job occurs before the next monthly snapshot.
    """
    building = _load("building.csv", parse_dates=["last_renovation"])
    maintenance = _load("maintenance_job.csv", parse_dates=["job_date"])
    inspection = _load("inspection.csv", parse_dates=["inspection_date"])
    complaint = _load("complaint.csv", parse_dates=["complaint_date"])
    room = _load("room.csv")
    site = _load("site.csv")

    # Complaint records belong to buildings through rooms.
    complaint = complaint.merge(
        room[["room_id", "building_id"]],
        on="room_id",
        how="left",
        validate="many_to_one",
    )

    # Use monthly snapshots. The first snapshot has a complete history window;
    # the last snapshot is excluded because it has no next monthly observation.
    min_date = min(
        maintenance["job_date"].min(),
        inspection["inspection_date"].min(),
        complaint["complaint_date"].min(),
    )
    max_date = maintenance["job_date"].max()

    start = min_date + pd.Timedelta(days=history_days)
    end = (max_date - pd.offsets.MonthBegin(1)).normalize()
    snapshots = pd.date_range(start=start, end=end, freq=snapshot_frequency)

    if len(snapshots) == 0:
        raise ValueError("Not enough historical data to create snapshots.")

    base = (
        building[
            [
                "building_id",
                "property_type",
                "construction_year",
                "floors",
                "total_area",
                "last_renovation",
                "site_id",
            ]
        ]
        .merge(site[["site_id", "zone", "city"]], on="site_id", how="left")
    )

    room_counts = (
        room.groupby("building_id")
        .size()
        .rename("room_count")
        .reset_index()
    )
    base = base.merge(room_counts, on="building_id", how="left")

    rows = []

    for snapshot_date in snapshots:
        snapshot_date = pd.Timestamp(snapshot_date)
        history_start = snapshot_date - pd.Timedelta(days=history_days)
        next_snapshot = snapshot_date + pd.offsets.MonthBegin(1)

        frame = base.copy()
        frame["snapshot_date"] = snapshot_date

        # Static / point-in-time-safe features.
        frame["building_age_years"] = (
            (snapshot_date - pd.to_datetime(
                frame["construction_year"].astype(str) + "-01-01"
            )).dt.days / 365.25
        ).round(2)

        renovation_known = frame["last_renovation"].notna() & (frame["last_renovation"] <= snapshot_date)
        frame["renovation_known_by_snapshot"] = renovation_known.astype(int)
        frame["years_since_last_renovation"] = (
            (snapshot_date - frame["last_renovation"]).dt.days / 365.25
        ).where(renovation_known, -1).round(2)

        # Historical maintenance features: strictly <= snapshot date.
        m = maintenance[
            (maintenance["job_date"] > history_start)
            & (maintenance["job_date"] <= snapshot_date)
        ]
        mg = (
            m.groupby("building_id")
            .agg(
                maintenance_jobs_180d=("job_id", "count"),
                maintenance_cost_180d=("cost", "sum"),
                emergency_jobs_180d=("emergency", "sum"),
                high_priority_jobs_180d=(
                    "priority",
                    lambda s: s.isin(["High", "Critical"]).sum(),
                ),
                avg_completion_days_180d=("completion_days", "mean"),
                last_maintenance_date=("job_date", "max"),
            )
            .reset_index()
        )
        frame = frame.merge(mg, on="building_id", how="left")

        frame["days_since_last_maintenance"] = (
            snapshot_date - frame["last_maintenance_date"]
        ).dt.days.fillna(9999).astype(int)
        frame = frame.drop(columns=["last_maintenance_date"])

        # Historical inspection features.
        i = inspection[
            (inspection["inspection_date"] > history_start)
            & (inspection["inspection_date"] <= snapshot_date)
        ]
        if not i.empty:
            ig = (
                i.groupby("building_id")
                .agg(
                    inspections_180d=("inspection_id", "count"),
                    avg_condition_score_180d=("condition_score", "mean"),
                    avg_issues_found_180d=("issues_found", "mean"),
                )
                .reset_index()
            )
            latest = (
                i.sort_values(["building_id", "inspection_date", "inspection_id"])
                .drop_duplicates("building_id", keep="last")
                [["building_id", "condition_score", "issues_found"]]
                .rename(
                    columns={
                        "condition_score": "latest_condition_score",
                        "issues_found": "latest_issues_found",
                    }
                )
            )
            ig = ig.merge(latest, on="building_id", how="left")
            frame = frame.merge(ig, on="building_id", how="left")

        # Historical complaint features through room -> building.
        c = complaint[
            (complaint["complaint_date"] > history_start)
            & (complaint["complaint_date"] <= snapshot_date)
        ]
        if not c.empty:
            cg = (
                c.groupby("building_id")
                .agg(
                    complaints_180d=("complaint_id", "count"),
                    unresolved_complaints_180d=(
                        "resolved",
                        lambda s: (~s).sum(),
                    ),
                )
                .reset_index()
            )
            frame = frame.merge(cg, on="building_id", how="left")

        # Target: simple YES/NO maintenance-required outcome.
        # Because this is a predictive model, the label must come from an
        # outcome after the snapshot rather than from the same features used
        # by the model. We use the next monthly observation as the label window
        # so there is no arbitrary 90-day business assumption.
        future = maintenance[
            (maintenance["job_date"] > snapshot_date)
            & (maintenance["job_date"] <= next_snapshot)
        ]
        future_target = (
            future.groupby("building_id")
            .size()
            .rename("future_maintenance_jobs")
            .reset_index()
        )
        frame = frame.merge(future_target, on="building_id", how="left")
        frame["maintenance_required"] = (
            frame["future_maintenance_jobs"].fillna(0).gt(0).astype(int)
        )
        frame = frame.drop(columns=["future_maintenance_jobs"])

        rows.append(frame)

    dataset = pd.concat(rows, ignore_index=True)

    # Columns that can identify a row but should not be model features.
    dataset = dataset.sort_values(["snapshot_date", "building_id"]).reset_index(drop=True)

    # Fill count-like historical features with zero. Keep continuous/categorical
    # missing values for the sklearn preprocessing pipeline to handle.
    count_columns = [
        "maintenance_jobs_180d",
        "maintenance_cost_180d",
        "emergency_jobs_180d",
        "high_priority_jobs_180d",
        "inspections_180d",
        "avg_condition_score_180d",
        "avg_issues_found_180d",
        "latest_condition_score",
        "latest_issues_found",
        "complaints_180d",
        "unresolved_complaints_180d",
        "days_since_last_maintenance",
    ]
    for col in count_columns:
        if col in dataset:
            dataset[col] = dataset[col].fillna(0)

    # Keep the snapshot date for temporal splitting, but do not keep the raw
    # renovation date: it was only needed to derive a point-in-time feature.
    dataset = dataset.drop(columns=["last_renovation"])

    # `snapshot_date` is retained deliberately: it is needed for temporal
    # train/validation/test splitting, but must not be passed to the model.
    return dataset


if __name__ == "__main__":
    df = build_maintenance_ml_dataset()
    output = DATA_DIR / "maintenance_ml_dataset.csv"
    df.to_csv(output, index=False)
    print(f"Saved: {output}")
    print(f"Rows: {len(df):,}")
    print(f"Buildings: {df['building_id'].nunique():,}")
    print(f"Snapshots: {df['snapshot_date'].nunique():,}")
    print("Target distribution:")
    print(df["maintenance_required"].value_counts(normalize=True).sort_index())
