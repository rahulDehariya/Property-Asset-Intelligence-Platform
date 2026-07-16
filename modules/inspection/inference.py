import joblib
import pandas as pd


def load_model():
    """
    Load trained inspection priority model.
    """

    return joblib.load(
        "models/inspection_model.pkl"
    )


def get_priority(score: float) -> str:
    """
    Convert inspection score to priority level.
    """

    if score >= 80:
        return "🔴 Critical"

    elif score >= 60:
        return "🟠 High"

    elif score >= 40:
        return "🟡 Medium"

    return "🟢 Low"


def predict_inspection(data: pd.DataFrame):
    """
    Predict inspection priority score.
    """

    model = load_model()

    score = model.predict(data)[0]

    priority = get_priority(score)

    return round(score, 2), priority