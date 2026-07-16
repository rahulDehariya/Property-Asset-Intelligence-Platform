# Create better features.
from config.config import (
    CURRENT_YEAR,
    AGE_WEIGHT,
    CONDITION_WEIGHT,
    COMPLAINT_WEIGHT,
    INCIDENT_WEIGHT,
    MAINTENANCE_WEIGHT
)
import numpy as np

def build_feature(df):
    df = df.copy()

    df["building_age"] = (
        CURRENT_YEAR - df["construction_year"]
    )

    return df
def create_inspection_target(df):
    """
    Create inspection priority score (0-100).
    """

    df = df.copy()

    score = (
        df["building_age"] * AGE_WEIGHT
        + (100 - df["avg_condition_score"]) * CONDITION_WEIGHT
        + df["complaint_count"] * COMPLAINT_WEIGHT
        + df["incident_count"] * INCIDENT_WEIGHT
        + df["maintenance_jobs"] * MAINTENANCE_WEIGHT
    )

    score = (
        (score - score.min())
        / (score.max() - score.min())
    ) * 100

    df["inspection_priority_score"] = score.round(2)

    return df