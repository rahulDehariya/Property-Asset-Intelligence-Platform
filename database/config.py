from pathlib import Path
import random

from faker import Faker

fake = Faker()

random.seed(42)
Faker.seed(42)

OUTPUT_DIR = Path("database/data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)