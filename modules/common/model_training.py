"""Model construction, splitting and validation helpers."""

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_validate
from xgboost import XGBClassifier


def temporal_split_data(df, date_column="snapshot_date", train_end="2025-06-01", validation_end="2025-12-01"):
    """
    Split a point-in-time dataset chronologically.

    Train:      dates <= train_end
    Validation: train_end < dates <= validation_end
    Test:       dates > validation_end

    This prevents future observations from leaking into model development.
    """
    if date_column not in df.columns:
        raise ValueError(f"Missing date column: {date_column}")

    dates = df[date_column].astype("datetime64[ns]")
    train_cutoff = np.datetime64(train_end)
    validation_cutoff = np.datetime64(validation_end)

    train = df[dates <= train_cutoff].copy()
    validation = df[(dates > train_cutoff) & (dates <= validation_cutoff)].copy()
    test = df[dates > validation_cutoff].copy()

    if train.empty or validation.empty or test.empty:
        raise ValueError(
            "Temporal split produced an empty partition. "
            "Check the dataset date range and split boundaries."
        )

    return train, validation, test


def build_baseline_model():
    return LogisticRegression(random_state=42, max_iter=1000)


def build_random_forest():
    return RandomForestClassifier(n_estimators=100, random_state=42)


def build_xgboost():
    return XGBClassifier(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        random_state=42,
        eval_metric="logloss",
    )


def train_model(model, X_train, y_train):
    model.fit(X_train, y_train)
    return model


def cross_validate_model(model, X_train, y_train, cv=5):
    scoring = {
        "accuracy": "accuracy",
        "precision": "precision",
        "recall": "recall",
        "f1": "f1",
        "roc_auc": "roc_auc",
    }

    cv_results = cross_validate(
        estimator=model,
        X=X_train,
        y=y_train,
        cv=cv,
        scoring=scoring,
        n_jobs=-1,
        return_train_score=False,
    )

    for metric in scoring:
        scores = cv_results[f"test_{metric}"]
        print(f"{metric.upper():<10} mean={np.mean(scores):.4f} std={np.std(scores):.4f}")

    return cv_results
