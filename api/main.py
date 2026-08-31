from fastapi import FastAPI

from api.predictor import predict
from api.schemas import MaintenanceRequest, MaintenanceResponse


app = FastAPI(
    title="Property Maintenance Prediction API",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict", response_model=MaintenanceResponse)
def predict_maintenance(request: MaintenanceRequest):
    prediction, probability = predict(request.model_dump())

    return {
        "maintenance_required": prediction,
        "risk_probability": probability,
    }