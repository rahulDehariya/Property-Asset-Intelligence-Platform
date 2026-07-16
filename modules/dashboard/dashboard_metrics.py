import pandas as pd


def calculate_dashboard_metrics(df: pd.DataFrame) -> dict:
    """
    Calculate portfolio-level dashboard metrics.
    """

    total_buildings = len(df)

    total_maintenance_cost = df["maintenance_cost"].sum()

    total_maintenance_jobs = df["maintenance_jobs"].sum()

    average_inspection_score = round(
        df["inspection_score"].mean(),
        2,
    )

    critical_buildings = len(
        df[
            (df["inspection_score"] < 60)
            | (df["complaint_count"] > 20)
            | (df["incident_count"] > 3)
        ]
    )

    portfolio_health_score = round(
        (
            df["inspection_score"].mean()
            * 0.7
            + (100 - critical_buildings / total_buildings * 100) * 0.3
        ),
        2,
    )

    return {
        "total_buildings": total_buildings,
        "total_maintenance_cost": total_maintenance_cost,
        "total_maintenance_jobs": total_maintenance_jobs,
        "average_inspection_score": average_inspection_score,
        "critical_buildings": critical_buildings,
        "portfolio_health_score": portfolio_health_score,
    }