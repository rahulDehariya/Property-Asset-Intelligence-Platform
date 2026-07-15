import pandas as pd


def correlation_matrix(df: pd.DataFrame) -> None:
    """
    Correlation with target.
    """

    print("=" * 60)
    print("CORRELATION")
    print("=" * 60)

    corr = (
        df.select_dtypes(include="number")
        .corr()["maintenance_required"]
        .sort_values(ascending=False)
    )

    print(corr)