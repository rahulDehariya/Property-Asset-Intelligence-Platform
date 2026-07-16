import pandas as pd


def check_missing_values(df: pd.DataFrame) -> None:
    """
    Display missing values.
    """

    print("=" * 60)
    print("MISSING VALUES")
    print("=" * 60)

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    if missing.empty:
        print("No Missing Values Found ✅")
    else:
        print(missing.sort_values(ascending=False))