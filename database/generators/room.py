import random
import pandas as pd
from database.config import fake, OUTPUT_DIR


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

