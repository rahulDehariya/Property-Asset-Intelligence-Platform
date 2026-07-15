from pathlib import Path
import pandas as pd
import random
from faker import Faker

fake = Faker()

random.seed(42)
Faker.seed(42)

OUTPUT_DIR = Path("database/data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def generate_room_status():
    df = pd.DataFrame(
        {
            "room_status_id": [1, 2, 3, 4],
            "status_code": [
                "Occupied",
                "Vacant",
                "Reserved",
                "Maintenance",
            ],
            "status_desc": [
                "Room is occupied",
                "Room is vacant",
                "Room is reserved",
                "Room under maintenance",
            ],
            "active": [True, True, True, True],
        }
    )

    df.to_csv(
        OUTPUT_DIR / "room_status.csv",
        index=False,
    )

    return df

def generate_tenancy_status():
    df = pd.DataFrame(
        {
            "tenancy_status_id": [1, 2, 3, 4],
            "status_code": [
                "Active",
                "Ending",
                "Expired",
                "Terminated",
            ],
            "status_desc": [
                "Current tenancy",
                "Ending soon",
                "Expired tenancy",
                "Terminated tenancy",
            ],
            "active": [True, True, True, True],
        }
    )

    df.to_csv(
        OUTPUT_DIR / "tenancy_status.csv",
        index=False,
    )

    return df

def generate_maintenance_status():
    df = pd.DataFrame(
        {
            "maintenance_status_id": [1, 2, 3, 4],
            "status_code": [
                "Open",
                "Assigned",
                "In Progress",
                "Completed",
            ],
            "status_desc": [
                "New job",
                "Assigned to operative",
                "Work in progress",
                "Completed successfully",
            ],
            "active": [True, True, True, True],
        }
    )

    df.to_csv(
        OUTPUT_DIR / "maintenance_status.csv",
        index=False,
    )

    return df

def generate_contract_status():
    df = pd.DataFrame(
        {
            "contract_status_id": [1, 2, 3],
            "status_code": [
                "Active",
                "Expired",
                "Terminated",
            ],
            "status_desc": [
                "Current contract",
                "Expired contract",
                "Contract terminated",
            ],
            "active": [True, True, True],
        }
    )

    df.to_csv(
        OUTPUT_DIR / "contract_status.csv",
        index=False,
    )

    return df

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

ROOM_RULES = {
    "Office": (80, 300),
    "School": (50, 150),
    "Hospital": (150, 500),
    "Residential": (20, 80),
    "Warehouse": (20, 40),
}

ROOM_TYPES = [
    "Office",
    "Classroom",
    "Ward",
    "Apartment",
    "Storage",
]

def generate_rooms(building_df: pd.DataFrame):

    rooms = []

    room_id = 1

    for _, building in building_df.iterrows():

        min_rooms, max_rooms = ROOM_RULES[
            building["property_type"]
        ]

        total_rooms = random.randint(
            min_rooms,
            max_rooms,
        )

        for i in range(total_rooms):

            rooms.append(
                {
                    "room_id": room_id,
                    "building_id": building["building_id"],
                    "room_code": f"RM-{room_id:05d}",
                    "room_desc": fake.word().title(),
                    "room_type": random.choice(
                        ROOM_TYPES
                    ),
                    "area": round(
                        random.uniform(20, 150),
                        2,
                    ),
                    "room_status_id": random.randint(
                        1,
                        4,
                    ),
                }
            )

            room_id += 1

    df = pd.DataFrame(rooms)

    df.to_csv(
        OUTPUT_DIR / "room.csv",
        index=False,
    )

    return df


def main():

    generate_room_status()
    generate_tenancy_status()
    generate_maintenance_status()
    generate_contract_status()

    generate_users()

    generate_sites()

    generate_contracts()
    site_df = generate_sites()
    contract_df = generate_contracts()
    building_df = generate_buildings(site_df)
    room_df = generate_rooms(building_df)

    print("Synthetic data generated successfully.")

if __name__ == "__main__":
    main()