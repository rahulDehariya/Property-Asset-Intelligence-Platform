import pandas as pd


def numerical_summary(df: pd.DataFrame) -> None:
    """
    Summary statistics.
    """

    print("=" * 60)
    print("NUMERICAL SUMMARY")
    print("=" * 60)

    print(df.describe())