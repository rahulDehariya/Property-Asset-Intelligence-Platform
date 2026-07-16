import pandas as pd


def target_distribution(df: pd.DataFrame) -> None:
    """
    Analyze target distribution.
    """

    print("=" * 60)
    print("TARGET DISTRIBUTION")
    print("=" * 60)

    print(df["maintenance_required"].value_counts())

    print()

    print(df["maintenance_required"].value_counts(normalize=True))