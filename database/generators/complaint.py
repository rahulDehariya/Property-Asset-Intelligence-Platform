import random

import pandas as pd

from database.config import fake, OUTPUT_DIR

CATEGORIES = [
    "Noise",
    "Cleaning",
    "Electrical",
    "Water Leak",
    "Heating",
    "Security",
    "Parking",
]


def generate_complaints(
    room_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate tenant complaints.
    """

    complaints = []

    complaint_id = 1

    for _, room in room_df.iterrows():

        room_status = room["room_status_id"]

        if room_status == 2:
            continue

        total = random.randint(0, 4)

        for _ in range(total):

            resolved = random.random() < 0.85

            complaints.append(
                {
                    "complaint_id": complaint_id,
                    "complaint_code": f"CMP-{complaint_id:06d}",
                    "room_id": room["room_id"],
                    "category": random.choice(CATEGORIES),
                    "complaint_date": fake.date_between(
                        start_date="-3y",
                        end_date="today",
                    ),
                    "resolved": resolved,
                }
            )

            complaint_id += 1

    df = pd.DataFrame(complaints)

    df.to_csv(
        OUTPUT_DIR / "complaint.csv",
        index=False,
    )

    print(f"Generated {len(df)} complaints.")

    return df