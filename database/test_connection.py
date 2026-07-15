from config.db_config import engine
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("SELECT current_user;"))
    print(result.fetchone())