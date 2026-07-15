import joblib
import pandas as pd


def load_model():
    """
    Load trained maintenance prediction model.
    """

    return joblib.load("models/maintenance_model.pkl")


def predict_maintenance(input_data: pd.DataFrame):
    """
    Predict maintenance risk for new building data.

    Returns:
        prediction (int)
        probability (float)
    """

    model = load_model()

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    return prediction, probability