from database.generators.maintenance import generate_maintenance_jobs
from database.generators.room import generate_rooms
from database.generators.lookup import (
    generate_contract_status,
    generate_maintenance_status,
    generate_room_status,
    generate_tenancy_status,
)
from database.generators.user import generate_users
from database.generators.site import generate_sites
from database.generators.building import generate_buildings
from database.generators.contract import generate_contracts
from database.generators.tenancy import generate_tenancies
from database.generators.payment import generate_payments
from database.generators.inspection import generate_inspections
from database.generators.complaint import generate_complaints
from database.generators.cleaning_schedule import generate_cleaning_schedule
from database.generators.incident import generate_incidents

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
    inspection_df = generate_inspections(
    building_df,
    user_df,
    )

    complaint_df = generate_complaints(
        room_df,
    )
    cleaning_df = generate_cleaning_schedule(
        room_df,
        user_df,
    )

    incident_df = generate_incidents(
        building_df,
        user_df,
    )

    print("Synthetic data generated successfully.")

if __name__ == "__main__":
    main()