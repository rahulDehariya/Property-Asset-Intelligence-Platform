from pathlib import Path
import pandas as pd
from sqlalchemy import text

from config.db_config import engine

DATA_DIR = Path("data")


DASHBOARD_DATASET_QUERY = """
WITH maintenance_summary AS (
    SELECT
        building_id,
        COUNT(*) AS maintenance_jobs,
        COALESCE(SUM(cost), 0) AS maintenance_cost
    FROM maintenance_job
    GROUP BY building_id
),

inspection_summary AS (
    SELECT
        building_id,
        COALESCE(AVG(condition_score), 100) AS inspection_score,
        COALESCE(SUM(issues_found), 0) AS total_issues
    FROM inspection
    GROUP BY building_id
),

complaint_summary AS (
    SELECT
        r.building_id,
        COUNT(c.complaint_id) AS complaint_count
    FROM complaint c
    JOIN room r
        ON c.room_id = r.room_id
    GROUP BY r.building_id
),

incident_summary AS (
    SELECT
        building_id,
        COUNT(*) AS incident_count
    FROM incident
    GROUP BY building_id
)

SELECT
    b.building_id,
    b.building_code,
    s.site_name,
    b.property_type,
    b.construction_year,
    b.floors,
    b.total_area,

    COALESCE(ms.maintenance_jobs, 0) AS maintenance_jobs,
    COALESCE(ms.maintenance_cost, 0) AS maintenance_cost,

    COALESCE(ins.inspection_score, 100) AS inspection_score,
    COALESCE(ins.total_issues, 0) AS total_issues,

    COALESCE(cs.complaint_count, 0) AS complaint_count,

    COALESCE(inc.incident_count, 0) AS incident_count,
    EXTRACT(YEAR FROM CURRENT_DATE) - b.construction_year AS building_age

FROM building b

JOIN site s
    ON b.site_id = s.site_id

LEFT JOIN maintenance_summary ms
    ON b.building_id = ms.building_id

LEFT JOIN inspection_summary ins
    ON b.building_id = ins.building_id

LEFT JOIN complaint_summary cs
    ON b.building_id = cs.building_id

LEFT JOIN incident_summary inc
    ON b.building_id = inc.building_id

ORDER BY b.building_id;
"""

def load_dashboard_dataset():

    if engine is not None:
        return pd.read_sql(
            text(DASHBOARD_DATASET_QUERY),
            engine,
        )

    return pd.read_csv(
        DATA_DIR / "dashboard_dataset.csv"
    )