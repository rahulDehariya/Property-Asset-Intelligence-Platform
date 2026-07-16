import random
import pandas as pd
from database.config import fake, OUTPUT_DIR

MAINTENANCE_TYPES = [
    "Electrical",
    "Plumbing",
    "HVAC",
    "Roof",
    "Painting",
    "Cleaning",
    "Fire Safety",
    "Lift",
]

COST_RULES = {
    "Electrical": 2000,
    "Plumbing": 1500,
    "HVAC": 5000,
    "Roof": 12000,
    "Painting": 3000,
    "Cleaning": 800,
    "Fire Safety": 7000,
    "Lift": 15000,
}


def generate_maintenance_jobs(
    building_df: pd.DataFrame,
    contract_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate realistic maintenance job data.

    Business Rules
    --------------
    - Older buildings generate more maintenance jobs.
    - Emergency jobs are always Critical priority.
    - Different maintenance types have different base costs.
    - Completion days depend on priority.
    """

    maintenance_jobs = []

    job_id = 1

    CURRENT_YEAR = 2026

    for _, building in building_df.iterrows():

        building_age = CURRENT_YEAR - building["construction_year"]

        # Older buildings require more maintenance
        if building_age > 40:
            total_jobs = random.randint(8, 15)

        elif building_age > 20:
            total_jobs = random.randint(5, 10)

        else:
            total_jobs = random.randint(2, 6)

        for _ in range(total_jobs):

            # Older buildings have more structural/electrical work
            if building_age > 40:
                maintenance_type = random.choices(
                    population=[
                        "Electrical",
                        "Plumbing",
                        "Roof",
                        "HVAC",
                        "Painting",
                    ],
                    weights=[30, 25, 20, 15, 10],
                    k=1,
                )[0]

            else:
                maintenance_type = random.choice(
                    MAINTENANCE_TYPES
                )

            base_cost = COST_RULES[maintenance_type]

            cost = round(
                random.uniform(
                    base_cost * 0.8,
                    base_cost * 1.4,
                ),
                2,
            )

            emergency = random.random() < 0.15

            if emergency:
                priority = "Critical"

            else:
                priority = random.choice(
                    [
                        "Low",
                        "Medium",
                        "High",
                    ]
                )

            if priority == "Critical":
                completion_days = random.randint(1, 3)

            elif priority == "High":
                completion_days = random.randint(2, 7)

            elif priority == "Medium":
                completion_days = random.randint(5, 14)

            else:
                completion_days = random.randint(10, 30)

            # Match contracts where possible
            matching_contracts = contract_df[
                contract_df["contract_type"] == maintenance_type
            ]

            if matching_contracts.empty:
                contract = contract_df.sample(1).iloc[0]

            else:
                contract = matching_contracts.sample(1).iloc[0]

            maintenance_jobs.append(
                {
                    "job_id": job_id,
                    "job_code": f"JOB-{job_id:06d}",
                    "site_id": building["site_id"],
                    "building_id": building["building_id"],
                    "job_type": maintenance_type,
                    "priority": priority,
                    "emergency": emergency,
                    "cost": cost,
                    "completion_days": completion_days,
                    "job_date": fake.date_between(
                        start_date="-3y",
                        end_date="today",
                    ),
                    "contract_id": contract["contract_id"],
                    "maintenance_status_id": random.randint(1, 4),
                }
            )

            job_id += 1

    df = pd.DataFrame(maintenance_jobs)

    df.to_csv(
        OUTPUT_DIR / "maintenance_job.csv",
        index=False,
    )

    print(f"Generated {len(df)} maintenance jobs.")

    return df