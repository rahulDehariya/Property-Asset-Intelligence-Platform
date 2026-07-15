# Create better features.
from config.config import CURRENT_YEAR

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
