import random

import pandas as pd

from database.config import fake, OUTPUT_DIR

INCIDENT_TYPES = [
    "Fire",
    "Water Leak",
    "Power Failure",
    "Security",
    "Lift Failure",
    "Structural Damage",
    "Gas Leak",
]


def generate_incidents(
    building_df: pd.DataFrame,
    user_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate building incident records.
    """

    incidents = []

    incident_id = 1

    CURRENT_YEAR = 2026

    for _, building in building_df.iterrows():

        building_age = CURRENT_YEAR - building["construction_year"]

        if building_age > 40:
            total_incidents = random.randint(3, 8)

        elif building_age > 20:
            total_incidents = random.randint(1, 5)

        else:
            total_incidents = random.randint(0, 2)

        for _ in range(total_incidents):

            user = user_df.sample(1).iloc[0]

            incidents.append(
                {
                    "incident_id": incident_id,
                    "incident_code": f"INC-{incident_id:06d}",
                    "incident_desc": fake.sentence(nb_words=6),
                    "incident_type": random.choice(
                        INCIDENT_TYPES
                    ),
                    "building_id": building["building_id"],
                    "resolved": random.random() < 0.85,
                    "user_account_id": user["user_account_id"],
                }
            )

            incident_id += 1

    df = pd.DataFrame(incidents)

    df.to_csv(
        OUTPUT_DIR / "incident.csv",
        index=False,
    )

    print(f"Generated {len(df)} incidents.")

    return df