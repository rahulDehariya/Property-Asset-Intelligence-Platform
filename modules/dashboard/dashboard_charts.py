import pandas as pd
import plotly.express as px


def property_type_distribution(df: pd.DataFrame):
    """
    Property distribution by type.
    """

    chart_df = (
        df.groupby("property_type")
        .size()
        .reset_index(name="count")
    )

    fig = px.pie(
        chart_df,
        names="property_type",
        values="count",
        title="Property Type Distribution",
    )

    return fig


def maintenance_cost_by_site(df: pd.DataFrame):
    """
    Total maintenance cost by site.
    """

    chart_df = (
        df.groupby("site_name", as_index=False)
        ["maintenance_cost"]
        .sum()
        .sort_values(
            "maintenance_cost",
            ascending=False,
        )
        .head(10)
    )

    fig = px.bar(
        chart_df,
        x="site_name",
        y="maintenance_cost",
        title="Top 10 Sites by Maintenance Cost",
    )

    return fig


def inspection_score_distribution(df: pd.DataFrame):
    """
    Inspection score distribution.
    """

    fig = px.histogram(
        df,
        x="inspection_score",
        nbins=20,
        title="Inspection Score Distribution",
    )

    return fig


def top_risk_buildings(df: pd.DataFrame):
    """
    Top 10 highest risk buildings.
    """

    dashboard_df = df.copy()

    dashboard_df["risk_score"] = (
        dashboard_df["maintenance_jobs"] * 0.25
        + (100 - dashboard_df["inspection_score"]) * 0.40
        + dashboard_df["complaint_count"] * 0.20
        + dashboard_df["incident_count"] * 0.15
    )

    dashboard_df = (
        dashboard_df.sort_values(
            "risk_score",
            ascending=False,
        )
        .head(10)
    )

    fig = px.bar(
        dashboard_df,
        x="risk_score",
        y="building_code",
        orientation="h",
        title="Top 10 Highest Risk Buildings",
    )

    fig.update_layout(
        yaxis=dict(autorange="reversed")
    )

    return fig