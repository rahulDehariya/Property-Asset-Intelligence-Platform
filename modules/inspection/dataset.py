import pandas as pd

from config.settings import USE_DATABASE, DATA_DIR

if USE_DATABASE:
    from config.db_config import engine
    from sqlalchemy import text

INSPECTION_DATASET_QUERY = """
SELECT
    b.building_id,
    b.building_code,
    b.property_type,
    b.construction_year,
    b.floors,
    b.total_area,

    COUNT(DISTINCT mj.job_id) AS maintenance_jobs,
    COALESCE(SUM(mj.cost),0) AS maintenance_cost,

    COALESCE(AVG(i.condition_score),100) AS avg_condition_score,
    COALESCE(SUM(i.issues_found),0) AS total_issues,

    COUNT(DISTINCT c.complaint_id) AS complaint_count,

    COUNT(DISTINCT inc.incident_id) AS incident_count

FROM building b

LEFT JOIN maintenance_job mj
    ON b.building_id = mj.building_id

LEFT JOIN inspection i
    ON b.building_id = i.building_id

LEFT JOIN room r
    ON b.building_id = r.building_id

LEFT JOIN complaint c
    ON r.room_id = c.room_id

LEFT JOIN incident inc
    ON b.building_id = inc.building_id

GROUP BY
    b.building_id,
    b.building_code,
    b.property_type,
    b.construction_year,
    b.floors,
    b.total_area
"""


def load_inspection_dataset():
    """
    Load inspection priority dataset.
    """

    if USE_DATABASE:
        return pd.read_sql(
            text(INSPECTION_DATASET_QUERY),
            engine,
        )

    return pd.read_csv(
        DATA_DIR / "inspection.csv"
    )