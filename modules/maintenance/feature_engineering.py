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

def create_target(df):

    risk_score = (
        (df["building_age"] > 30).astype(int) * 2 +
        (df["avg_condition_score"] < 60).astype(int) * 3 +
        (df["maintenance_jobs"] > 8).astype(int) * 2 +
        (df["complaint_count"] > 5).astype(int) +
        (df["incident_count"] > 2).astype(int)
    )

    df["maintenance_required"] = (
        risk_score >= 5
    ).astype(int)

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