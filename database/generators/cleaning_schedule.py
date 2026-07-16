import random

import pandas as pd

from database.config import fake, OUTPUT_DIR


def generate_cleaning_schedule(
    room_df: pd.DataFrame,
    user_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate cleaning schedule data.
    """

    cleaning_schedule = []

    cleaning_id = 1

    cleaners = user_df[user_df["cleaner"] == True]

    if cleaners.empty:
        cleaners = user_df

    for _, room in room_df.iterrows():

        total_cleanings = random.randint(2, 12)

        for _ in range(total_cleanings):

            cleaner = cleaners.sample(1).iloc[0]

            cleaning_schedule.append(
                {
                    "cleaning_id": cleaning_id,
                    "room_id": room["room_id"],
                    "cleaning_date": fake.date_between(
                        start_date="-2y",
                        end_date="today",
                    ),
                    "frequency": random.choice(
                        [7, 14, 30]
                    ),
                    "completed": random.random() < 0.95,
                    "user_account_id": cleaner["user_account_id"],
                }
            )

            cleaning_id += 1

    df = pd.DataFrame(cleaning_schedule)

    df.to_csv(
        OUTPUT_DIR / "cleaning_schedule.csv",
        index=False,
    )

    print(f"Generated {len(df)} cleaning schedules.")

    return df