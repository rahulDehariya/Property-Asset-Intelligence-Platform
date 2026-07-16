# Train the algorithm.
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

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

