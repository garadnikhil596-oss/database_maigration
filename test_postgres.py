from connection import get_target_connection
from sqlalchemy import text

engine = get_target_connection()

try:
    with engine.connect() as conn:

        print("PostgreSQL Connected Successfully!")

        db = conn.execute(
            text("SELECT current_database()")
        ).scalar()

        print("Database Name:", db)

        conn.commit()

except Exception as e:
    print("Connection Error:", e)

finally:
    engine.dispose()