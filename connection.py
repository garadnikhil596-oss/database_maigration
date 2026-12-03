
import pyodbc
from sqlalchemy import create_engine, URL
from config import SOURCE_CONFIG, TARGET_CONFIG


def get_source_connection():

    connection_string = (
        f"DRIVER={{{SOURCE_CONFIG['driver']}}};"
        f"SERVER={SOURCE_CONFIG['server']};"
        f"DATABASE={SOURCE_CONFIG['database']};"
        "Trusted_Connection=yes;"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    return pyodbc.connect(connection_string)


def get_target_connection():

    url = URL.create(
        "postgresql+psycopg2",
        username=TARGET_CONFIG["username"],
        password=TARGET_CONFIG["password"],
        host=TARGET_CONFIG["host"],
        port=TARGET_CONFIG["port"],
        database=TARGET_CONFIG["database"]
    )

    return create_engine(url, pool_pre_ping=True)
