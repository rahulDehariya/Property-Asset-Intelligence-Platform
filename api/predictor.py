import mlflow
import pandas as pd


MODEL_URI = "models:/m-953c204d1e824def9dcfc6dca24864ca"

model = mlflow.sklearn.load_model(MODEL_URI)


def predict(data: dict) -> tuple[int, float]:
    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)
    probability = model.predict_proba(input_df)[:, 1]

    return int(prediction[0]), float(probability[0])