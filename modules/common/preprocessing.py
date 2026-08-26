"""Reusable preprocessing helpers for the ML pipelines."""

import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


TARGET_COLUMN = "maintenance_required_next_90d"


def drop_unused_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Remove identifiers and temporal metadata that must not become features."""
    df = df.copy()

    columns_to_drop = [
        "building_id",      # entity identifier
        "site_id",          # entity identifier
        "building_code",    # identifier, if present in older datasets
        "construction_year",# represented by point-in-time building_age_years
        "snapshot_date",    # used for temporal splitting, not a model feature
    ]

    return df.drop(columns=columns_to_drop, errors="ignore")


def split_features_target(df: pd.DataFrame):
    """Separate model features from the maintenance prediction target."""
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Missing target column: {TARGET_COLUMN}")

    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]

    return X, y


def build_preprocessor():
    """Build a leakage-safe preprocessing pipeline."""
    categorical_selector = make_column_selector(dtype_include=object)
    numerical_selector = make_column_selector(dtype_exclude=object)

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    numerical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("categorical", categorical_pipeline, categorical_selector),
            ("numerical", numerical_pipeline, numerical_selector),
        ]
    )
