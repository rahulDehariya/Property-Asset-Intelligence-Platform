import random
import pandas as pd
from database.config import fake, OUTPUT_DIR

def generate_users(n_users: int = 50):

    users = []

    for user_id in range(1, n_users + 1):

        users.append(
            {
                "user_account_id": user_id,
                "username": fake.name(),
                "contractor": random.choice([True, False]),
                "cleaner": random.choice([True, False]),
                "manager": random.choice([True, False]),
                "inspector": random.choice([True, False]),
                "job_operative": random.choice([True, False]),
                "active": random.choice([True, False]),
            }
        )

    df = pd.DataFrame(users)

    df.to_csv(
        OUTPUT_DIR / "user_account.csv",
        index=False,
    )

    return df
