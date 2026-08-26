"""Model construction, temporal splitting and validation helpers."""

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_validate
from xgboost import XGBClassifier


def temporal_split_data(df, date_column="snapshot_date", train_end="2025-08-01", validation_end="2025-12-01"):
    """Chronological train/validation/test split for point-in-time prediction."""
    dates = np.asarray(df[date_column].astype("datetime64[ns]"))
    train_cutoff = np.datetime64(train_end)
    validation_cutoff = np.datetime64(validation_end)

    train = df[dates <= train_cutoff].copy()
    validation = df[(dates > train_cutoff) & (dates <= validation_cutoff)].copy()
    test = df[dates > validation_cutoff].copy()

    if min(len(train), len(validation), len(test)) == 0:
        raise ValueError("Temporal split produced an empty partition.")

    return train, validation, test


def build_baseline_model():
    return LogisticRegression(random_state=42, max_iter=2000, class_weight="balanced", solver="liblinear")


def build_random_forest():
    return RandomForestClassifier(
        n_estimators=300,
        min_samples_leaf=3,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )


def build_xgboost():
    return XGBClassifier(
        n_estimators=300,
        max_depth=4,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        eval_metric="logloss",
        random_state=42,
        n_jobs=4,
    )


def train_model(model, X_train, y_train):
    model.fit(X_train, y_train)
    return model


def cross_validate_model(model, X_train, y_train, cv=5):
    scoring = {"accuracy": "accuracy", "precision": "precision", "recall": "recall", "f1": "f1", "roc_auc": "roc_auc"}
    return cross_validate(model, X_train, y_train, cv=cv, scoring=scoring, n_jobs=-1, return_train_score=False)
