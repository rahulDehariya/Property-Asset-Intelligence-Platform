import joblib
from pathlib import Path

MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)


def save_model(model, model_name: str):
    joblib.dump(
        model,
        MODEL_DIR / model_name,
    )

    print(f"{model_name} saved successfully.")