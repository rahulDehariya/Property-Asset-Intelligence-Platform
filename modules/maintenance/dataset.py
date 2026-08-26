from pathlib import Path

import pandas as pd
from sqlalchemy import text

from config.db_config import engine

DATA_DIR = Path("data")


# Point-in-time-correct training dataset.
#
# Each row represents one building at one monthly snapshot date.
# Features use only records available on/before snapshot_date.
# Target = at least one maintenance job in the following 90 days.
#
# IMPORTANT:
# incident has no event date in the current schema, so it is intentionally
# excluded from this predictive dataset. Using its full historical count
# would leak future information into older snapshots.
MAINTENANCE_DATASET_QUERY = """
WITH params AS (
    SELECT
        180::int AS history_days,
        90::int AS horizon_days
),

snapshot_dates AS (
    SELECT generate_series(
        date_trunc(
            'month',
            (SELECT MIN(job_date) FROM maintenance_job)
            + (SELECT history_days FROM params) * INTERVAL '1 day'
        )::date,
        date_trunc(
            'month',
            (SELECT MAX(job_date) FROM maintenance_job)
            - (SELECT horizon_days FROM params) * INTERVAL '1 day'
        )::date,
        INTERVAL '1 month'
    )::date AS snapshot_date
),

room_counts AS (
    SELECT
        building_id,
        COUNT(*) AS room_count
    FROM room
    GROUP BY building_id
),

building_snapshots AS (
    SELECT
        b.building_id,
        b.site_id,
        b.property_type,
        b.construction_year,
        b.floors,
        b.total_area,
        b.last_renovation,
        s.zone,
        s.city,
        COALESCE(rc.room_count, 0) AS room_count,
        sd.snapshot_date
    FROM building b
    LEFT JOIN site s
        ON s.site_id = b.site_id
    LEFT JOIN room_counts rc
        ON rc.building_id = b.building_id
    CROSS JOIN snapshot_dates sd
),

maintenance_history AS (
    SELECT
        bs.building_id,
        bs.snapshot_date,
        mj.job_id,
        mj.cost,
        mj.emergency,
        mj.priority,
        mj.completion_days,
        mj.job_date,
        ROW_NUMBER() OVER (
            PARTITION BY bs.building_id, bs.snapshot_date
            ORDER BY mj.job_date DESC, mj.job_id DESC
        ) AS rn
    FROM building_snapshots bs
    LEFT JOIN maintenance_job mj
        ON mj.building_id = bs.building_id
       AND mj.job_date > bs.snapshot_date
           - (SELECT history_days FROM params) * INTERVAL '1 day'
       AND mj.job_date <= bs.snapshot_date
),

maintenance_features AS (
    SELECT
        building_id,
        snapshot_date,
        COUNT(job_id) AS maintenance_jobs_180d,
        COALESCE(SUM(cost), 0) AS maintenance_cost_180d,
        COALESCE(SUM(CASE WHEN emergency THEN 1 ELSE 0 END), 0)
            AS emergency_jobs_180d,
        COALESCE(SUM(
            CASE WHEN priority IN ('High', 'Critical') THEN 1 ELSE 0 END
        ), 0) AS high_priority_jobs_180d,
        AVG(completion_days) AS avg_completion_days_180d,
        MAX(job_date) AS last_maintenance_date
    FROM maintenance_history
    GROUP BY building_id, snapshot_date
),

inspection_history AS (
    SELECT
        bs.building_id,
        bs.snapshot_date,
        i.inspection_id,
        i.condition_score,
        i.issues_found,
        i.inspection_date,
        ROW_NUMBER() OVER (
            PARTITION BY bs.building_id, bs.snapshot_date
            ORDER BY i.inspection_date DESC, i.inspection_id DESC
        ) AS rn
    FROM building_snapshots bs
    LEFT JOIN inspection i
        ON i.building_id = bs.building_id
       AND i.inspection_date > bs.snapshot_date
           - (SELECT history_days FROM params) * INTERVAL '1 day'
       AND i.inspection_date <= bs.snapshot_date
),

inspection_features AS (
    SELECT
        building_id,
        snapshot_date,
        COUNT(inspection_id) AS inspections_180d,
        AVG(condition_score) AS avg_condition_score_180d,
        AVG(issues_found) AS avg_issues_found_180d,
        MAX(CASE WHEN rn = 1 THEN condition_score END)
            AS latest_condition_score,
        MAX(CASE WHEN rn = 1 THEN issues_found END)
            AS latest_issues_found
    FROM inspection_history
    GROUP BY building_id, snapshot_date
),

complaint_history AS (
    SELECT
        bs.building_id,
        bs.snapshot_date,
        c.complaint_id,
        c.resolved
    FROM building_snapshots bs
    JOIN room r
        ON r.building_id = bs.building_id
    JOIN complaint c
        ON c.room_id = r.room_id
       AND c.complaint_date > bs.snapshot_date
           - (SELECT history_days FROM params) * INTERVAL '1 day'
       AND c.complaint_date <= bs.snapshot_date
),

complaint_features AS (
    SELECT
        building_id,
        snapshot_date,
        COUNT(complaint_id) AS complaints_180d,
        SUM(CASE WHEN NOT resolved THEN 1 ELSE 0 END)
            AS unresolved_complaints_180d
    FROM complaint_history
    GROUP BY building_id, snapshot_date
),

future_maintenance AS (
    SELECT
        bs.building_id,
        bs.snapshot_date,
        COUNT(mj.job_id) AS future_maintenance_jobs_90d
    FROM building_snapshots bs
    LEFT JOIN maintenance_job mj
        ON mj.building_id = bs.building_id
       AND mj.job_date > bs.snapshot_date
       AND mj.job_date <= bs.snapshot_date
           + (SELECT horizon_days FROM params) * INTERVAL '1 day'
    GROUP BY bs.building_id, bs.snapshot_date
)

SELECT
    bs.building_id,
    bs.site_id,
    bs.property_type,
    bs.zone,
    bs.city,
    bs.construction_year,
    bs.floors,
    bs.total_area,
    bs.room_count,
    bs.snapshot_date,

    ROUND(
        (
            bs.snapshot_date
            - make_date(bs.construction_year, 1, 1)
        ) / 365.25,
        2
    ) AS building_age_years,

    CASE
        WHEN bs.last_renovation IS NOT NULL
         AND bs.last_renovation <= bs.snapshot_date
        THEN 1
        ELSE 0
    END AS renovation_known_by_snapshot,

    CASE
        WHEN bs.last_renovation IS NOT NULL
         AND bs.last_renovation <= bs.snapshot_date
        THEN ROUND(
            (bs.snapshot_date - bs.last_renovation) / 365.25,
            2
        )
        ELSE -1
    END AS years_since_last_renovation,

    COALESCE(mf.maintenance_jobs_180d, 0)
        AS maintenance_jobs_180d,
    COALESCE(mf.maintenance_cost_180d, 0)
        AS maintenance_cost_180d,
    COALESCE(mf.emergency_jobs_180d, 0)
        AS emergency_jobs_180d,
    COALESCE(mf.high_priority_jobs_180d, 0)
        AS high_priority_jobs_180d,
    COALESCE(mf.avg_completion_days_180d, 0)
        AS avg_completion_days_180d,
    COALESCE(
        bs.snapshot_date - mf.last_maintenance_date,
        9999
    ) AS days_since_last_maintenance,

    COALESCE(ifx.inspections_180d, 0)
        AS inspections_180d,
    COALESCE(ifx.avg_condition_score_180d, 0)
        AS avg_condition_score_180d,
    COALESCE(ifx.avg_issues_found_180d, 0)
        AS avg_issues_found_180d,
    COALESCE(ifx.latest_condition_score, 0)
        AS latest_condition_score,
    COALESCE(ifx.latest_issues_found, 0)
        AS latest_issues_found,

    COALESCE(cf.complaints_180d, 0)
        AS complaints_180d,
    COALESCE(cf.unresolved_complaints_180d, 0)
        AS unresolved_complaints_180d,

    CASE
        WHEN fm.future_maintenance_jobs_90d > 0 THEN 1
        ELSE 0
    END AS maintenance_required_next_90d

FROM building_snapshots bs
LEFT JOIN maintenance_features mf
    ON mf.building_id = bs.building_id
   AND mf.snapshot_date = bs.snapshot_date
LEFT JOIN inspection_features ifx
    ON ifx.building_id = bs.building_id
   AND ifx.snapshot_date = bs.snapshot_date
LEFT JOIN complaint_features cf
    ON cf.building_id = bs.building_id
   AND cf.snapshot_date = bs.snapshot_date
LEFT JOIN future_maintenance fm
    ON fm.building_id = bs.building_id
   AND fm.snapshot_date = bs.snapshot_date
ORDER BY bs.snapshot_date, bs.building_id
"""


def load_maintenance_dataset() -> pd.DataFrame:
    """Load the point-in-time-correct maintenance ML dataset."""
    if engine is not None:
        return pd.read_sql(text(MAINTENANCE_DATASET_QUERY), engine)

    return pd.read_csv(
        DATA_DIR / "maintenance_ml_dataset.csv",
        parse_dates=["snapshot_date"],
    )
