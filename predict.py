import joblib
import pandas as pd


def main():

    pipeline = joblib.load(
        "models/maintenance_model.pkl"
    )

    new_building = pd.DataFrame(
        {
            "property_type": ["School"],
            "floors": [3],
            "total_area": [12000],
            "maintenance_jobs": [8],
            "maintenance_cost": [95000],
            "avg_condition_score": [45],
            "total_issues": [18],
            "complaint_count": [12],
            "incident_count": [3],
            "building_age": [35],
        }
    )

    prediction = pipeline.predict(new_building)[0]
    probability = pipeline.predict_proba(new_building)[0][1]

    print("=" * 60)
    print("MAINTENANCE PREDICTION")
    print("=" * 60)

    if prediction == 1:
        print("Prediction : Maintenance Required")
    else:
        print("Prediction : No Maintenance Required")

    print(f"Risk Score : {probability:.2%}")


if __name__ == "__main__":
    main()