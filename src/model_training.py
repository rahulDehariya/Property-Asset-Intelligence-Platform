# Train the algorithm.
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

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
    """
    Create baseline Logistic Regression model.
    """
    return LogisticRegression(
        random_state=42,
        max_iter=1000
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

