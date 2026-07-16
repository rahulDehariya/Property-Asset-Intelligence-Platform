import random
from datetime import timedelta

import pandas as pd

from database.config import fake, OUTPUT_DIR


def generate_tenancies(
    room_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate realistic tenancy data.
    """

    tenancies = []

    tenancy_id = 1

    CURRENT_YEAR = 2026

    for _, room in room_df.iterrows():

        room_status = room["room_status_id"]

        # Skip some vacant rooms
        if room_status == 2 and random.random() < 0.5:
            continue

        tenant_start = fake.date_between(
            start_date="-10y",
            end_date="-30d",
        )

        tenancy_status = random.choices(
            population=[1, 2, 3, 4],
            weights=[60, 15, 20, 5],
            k=1,
        )[0]

        if tenancy_status == 1:
            tenant_end = None

        elif tenancy_status == 2:
            tenant_end = fake.date_between(
                start_date="today",
                end_date="+60d",
            )

        else:
            tenant_end = tenant_start + timedelta(
                days=random.randint(365, 3650)
            )

        monthly_rent = round(
            room["area"] * random.uniform(8, 15),
            2,
        )

        tenancies.append(
            {
                "tenancy_id": tenancy_id,
                "tenancy_code": f"TEN-{tenancy_id:06d}",
                "room_id": room["room_id"],
                "tenant_start": tenant_start,
                "tenant_end": tenant_end,
                "monthly_rent": monthly_rent,
                "tenancy_status_id": tenancy_status,
            }
        )

        tenancy_id += 1

    df = pd.DataFrame(tenancies)

    df.to_csv(
        OUTPUT_DIR / "tenancy.csv",
        index=False,
    )

    print(f"Generated {len(df)} tenancies.")

    return df