# Train the algorithm.
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import cross_validate


def split_data(X, y):
    """
    Split data into training and testing sets.
    """

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state= 42,
        stratify=y,
    )
# Stratify=y to preserve the same class distribution in both the training and testing datasets.

def build_baseline_model():
    return LogisticRegression(
        random_state=42,
        max_iter=1000
    )

def build_random_forest():
    return RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

def build_xgboost():
    """
    Create XGBoost model.
    """
    return XGBClassifier(
        n_estimators=100,
        max_depth=6,
        learning_rate=0.1,
        random_state=42,
        eval_metric="logloss",
    )
def split_regression_data(X, y):
    """
    Split regression dataset.
    """

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
)

def train_model(model, X_train, y_train):
    """
    Train machine learning model.
    """
    model.fit(
        X_train,
        y_train
    )
    return model

def cross_validate_model(model, X_train, y_train, cv=5):
    """
    cv : int, default=5
    Number of cross-validation folds.
    """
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
    print("\n" + "=" * 60)
    print(f"{cv}-Fold Cross Validation")
    print("=" * 60)
    for metric in scoring.keys():
        scores = cv_results[f"test_{metric}"]

        print(f"\n{metric.upper()}")
        print(f"Mean : {np.mean(scores):.4f}")
        print(f"Std  : {np.std(scores):.4f}")

    print("=" * 60)

    return cv_results



