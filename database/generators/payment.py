import random
import pandas as pd
from database.config import fake, OUTPUT_DIR


def generate_payments(
    tenancy_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate realistic payment history.
    """

    payments = []

    payment_id = 1

    for _, tenancy in tenancy_df.iterrows():

        tenancy_status = tenancy["tenancy_status_id"]

        if tenancy_status == 1:
            months = random.randint(6, 18)

        elif tenancy_status == 2:
            months = random.randint(6, 18)

        else:
            months = random.randint(6, 18)

        late_probability = (
            0.10
            if tenancy_status == 1
            else 0.20
        )

        for _ in range(months):

            payments.append(
                {
                    "payment_id": payment_id,
                    "payment_code": f"PAY-{payment_id:07d}",
                    "tenancy_id": tenancy["tenancy_id"],
                    "payment_date": fake.date_between(
                        start_date="-3y",
                        end_date="today",
                    ),
                    "amount": round(
                        tenancy["monthly_rent"]
                        * random.uniform(0.98, 1.02),
                        2,
                    ),
                    "late_payment": (
                        random.random()
                        < late_probability
                    ),
                }
            )

            payment_id += 1

    df = pd.DataFrame(payments)

    df.to_csv(
        OUTPUT_DIR / "payment.csv",
        index=False,
    )

    print(f"Generated {len(df)} payments.")

    return df