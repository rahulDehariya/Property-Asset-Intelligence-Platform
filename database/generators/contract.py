import random
import pandas as pd
from database.config import fake, OUTPUT_DIR


CONTRACT_TYPES = [
    "Electrical",
    "HVAC",
    "Cleaning",
    "Security",
    "Fire Safety",
]
def generate_contracts(n_contracts: int = 30):

    contracts = []

    for contract_id in range(1, n_contracts + 1):

        contracts.append(
            {
                "contract_id": contract_id,
                "supplier_name": fake.company(),
                "contract_type": random.choice(CONTRACT_TYPES),
                "start_date": fake.date_between("-5y", "-2y"),
                "end_date": fake.date_between("today", "+2y"),
                "contract_value": round(
                    random.uniform(10000, 500000),
                    2,
                ),
                "contract_status_id": random.randint(1, 3),
            }
        )

    df = pd.DataFrame(contracts)

    df.to_csv(
        OUTPUT_DIR / "contract.csv",
        index=False,
    )

    return df
