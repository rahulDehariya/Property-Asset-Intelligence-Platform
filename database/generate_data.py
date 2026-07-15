from generators.maintenance import generate_maintenance_jobs
from generators.room import generate_rooms
from generators.lookup import (
    generate_contract_status,
    generate_maintenance_status,
    generate_room_status,
    generate_tenancy_status
)
from generators.user import generate_users
from generators.site import generate_sites
from generators.building import generate_buildings
from generators.contract import generate_contracts
from generators.tenancy import generate_tenancies
from generators.payment import generate_payments

def main():
    generate_room_status()
    generate_tenancy_status()
    generate_maintenance_status()
    generate_contract_status()

    user_df = generate_users()

    site_df = generate_sites()

    contract_df = generate_contracts()

    building_df = generate_buildings(site_df)

    room_df = generate_rooms(building_df)

    maintenance_df = generate_maintenance_jobs(
            building_df,
            contract_df,
    )
    tenancy_df = generate_tenancies(room_df)

    payment_df = generate_payments(tenancy_df)

    print("Synthetic data generated successfully.")

if __name__ == "__main__":
    main()