import joblib
from pathlib import Path


MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)


def save_model(model):

    joblib.dump(
        model,
        MODEL_DIR / "maintenance_model.pkl",
    )

    print("Model Saved Successfully")