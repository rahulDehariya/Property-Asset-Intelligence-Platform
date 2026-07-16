
from pathlib import Path
import os

USE_DATABASE = os.getenv("USE_DATABASE", "true").lower() == "true"

DATA_DIR = Path("data")