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


def main():

    generate_room_status()
    generate_tenancy_status()
    generate_maintenance_status()
    generate_contract_status()

    generate_users()

    generate_sites()

    generate_contracts()

    print("Synthetic data generated successfully.")

if __name__ == "__main__":
    main()