from pathlib import Path
import pandas as pd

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


def main():
    generate_room_status()
    generate_tenancy_status()
    generate_maintenance_status()
    generate_contract_status()

    print("Lookup tables generated successfully.")

if __name__ == "__main__":
    main()