import random
import pandas as pd
from database.config import (fake, OUTPUT_DIR)

floors = random.randint(1, 20)
PROPERTY_RULES = {
    "Office": {
        "floors": (5, 15),
        "area": (8000, 30000),
    },
    "School": {
        "floors": (2, 5),
        "area": (5000, 15000),
    },
    "Hospital": {
        "floors": (3, 10),
        "area": (12000, 40000),
    },
    "Residential": {
        "floors": (1, 8),
        "area": (1000, 10000),
    },
    "Warehouse": {
        "floors": (1, 2),
        "area": (10000, 50000),
    },
}
def generate_buildings(
    site_df: pd.DataFrame,
    n_buildings: int = 500,
):

    buildings = []

    for building_id in range(1, n_buildings + 1):

        site = site_df.sample(1).iloc[0]

        property_type = random.choice(
            list(PROPERTY_RULES.keys())
        )

        rule = PROPERTY_RULES[property_type]

        construction_year = random.randint(1970, 2024)

        buildings.append(
            {
                "building_id": building_id,
                "site_id": site["site_id"],
                "building_code": f"BLD-{building_id:04d}",
                "building_desc": fake.street_name(),
                "asset_number": f"AST-{100000 + building_id}",
                "property_type": property_type,
                "construction_year": construction_year,
                "floors": random.randint(
                    *rule["floors"]
                ),
                "total_area": round(
                    random.uniform(*rule["area"]),
                    2,
                ),
                "last_renovation": fake.date_between(
                    "-10y",
                    "today",
                ),
            }
        )

    df = pd.DataFrame(buildings)

    df.to_csv(
        OUTPUT_DIR / "building.csv",
        index=False,
    )

    return df
