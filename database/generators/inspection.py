import random

import pandas as pd

from database.config import fake, OUTPUT_DIR


def generate_inspections(
    building_df: pd.DataFrame,
    user_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate realistic building inspection records.
    """

    inspections = []

    inspection_id = 1

    inspectors = user_df[user_df["inspector"] == True]

    if inspectors.empty:
        inspectors = user_df

    CURRENT_YEAR = 2026

    for _, building in building_df.iterrows():

        building_age = CURRENT_YEAR - building["construction_year"]

        if building_age > 40:
            total_inspections = random.randint(8, 12)

        elif building_age > 20:
            total_inspections = random.randint(5, 8)

        else:
            total_inspections = random.randint(2, 5)

        for _ in range(total_inspections):

            inspector = inspectors.sample(1).iloc[0]

            condition_score = max(
                20,
                min(
                    100,
                    int(
                        random.gauss(
                            90 - building_age * 0.6,
                            8,
                        )
                    ),
                ),
            )

            issues_found = max(
                0,
                int((100 - condition_score) / 10)
            )

            inspections.append(
                {
                    "inspection_id": inspection_id,
                    "inspection_code": f"INSP-{inspection_id:06d}",
                    "site_id": building["site_id"],
                    "building_id": building["building_id"],
                    "inspection_date": fake.date_between(
                        start_date="-3y",
                        end_date="today",
                    ),
                    "user_account_id": inspector["user_account_id"],
                    "condition_score": condition_score,
                    "issues_found": issues_found,
                }
            )

            inspection_id += 1

    df = pd.DataFrame(inspections)

    df.to_csv(
        OUTPUT_DIR / "inspection.csv",
        index=False,
    )

    print(f"Generated {len(df)} inspections.")

    return df