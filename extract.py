import pandas as pd
from connection import get_source_connection, get_target_connection


def extract_data():

    source_conn = get_source_connection()

    try:
        query = "SELECT * FROM dbo.Employees"

        df = pd.read_sql_query(
            query,
            source_conn
        )

        print("Data Extracted Successfully!")
        print("Total Records:", len(df))
        print(df)

        return df

    finally:
        source_conn.close()


if __name__ == "__main__":
    extract_data()