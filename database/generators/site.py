import random
import pandas as pd
from database.config import fake, OUTPUT_DIR

# Site
SITE_TYPES = [
    "Office",
    "School",
    "Hospital",
    "Residential",
    "Warehouse",
]

ZONES = [
    "North",
    "South",
    "East",
    "West",
    "Central",
]
def generate_sites(n_sites: int = 20):

    sites = []

    for site_id in range(1, n_sites + 1):

        sites.append(
            {
                "site_id": site_id,
                "site_name": fake.company(),
                "site_desc": fake.catch_phrase(),
                "site_type": random.choice(SITE_TYPES),
                "description": fake.sentence(),
                "zone": random.choice(ZONES),
                "city": fake.city(),
            }
        )

    df = pd.DataFrame(sites)

    df.to_csv(
        OUTPUT_DIR / "site.csv",
        index=False,
    )

    return df
