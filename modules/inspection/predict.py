import pandas as pd

from modules.inspection.inference import (
    predict_inspection,
)


def main():

    new_building = pd.DataFrame(
        {
            "property_type": ["School"],
            "floors": [4],
            "total_area": [18000],
            "maintenance_jobs": [10],
            "maintenance_cost": [120000],
            "avg_condition_score": [42],
            "total_issues": [25],
            "complaint_count": [18],
            "incident_count": [5],
            "building_age": [40],
        }
    )

    score, priority = predict_inspection(
        new_building
    )

    print("=" * 60)
    print("INSPECTION PRIORITY")
    print("=" * 60)

    print(f"Inspection Score : {score}")
    print(f"Priority         : {priority}")


if __name__ == "__main__":
    main()