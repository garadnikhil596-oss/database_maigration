
import pandas as pd
from sqlalchemy import inspect, text
from connection import get_target_connection


def transform_data(df):

    print("\n----- TRANSFORMATION STARTED -----")

    df = df.copy()

    # 1. Column names lowercase
    df.columns = df.columns.str.lower()

    # 2. Remove duplicate records
    duplicate_count = df.duplicated().sum()
    print("Duplicate Records:", duplicate_count)

    df = df.drop_duplicates()

    # 3. Remove NULL EmployeeID
    df = df.dropna(subset=["employeeid"])

    # 4. Convert EmployeeID to integer
    df["employeeid"] = pd.to_numeric(
        df["employeeid"], errors="coerce"
    )

    df = df.dropna(subset=["employeeid"])
    df["employeeid"] = df["employeeid"].astype(int)

    # 5. Validate Salary
    df["salary"] = pd.to_numeric(
        df["salary"], errors="coerce"
    )

    df = df.dropna(subset=["salary"])
    df = df[df["salary"] >= 0]

    print("Final Records:", len(df))
    print("----- TRANSFORMATION COMPLETED -----")

    return df


def load_data(df):

    print("\n----- POSTGRESQL LOAD STARTED -----")

    df = transform_data(df)

    engine = get_target_connection()

    try:

        with engine.begin() as conn:

            # Check PostgreSQL table
            inspector = inspect(conn)

            if inspector.has_table(
                "employees", schema="public"
            ):

                print("Target table exists!")

                # Fetch existing EmployeeIDs
                existing_df = pd.read_sql_query(
                    text("""
                        SELECT employeeid
                        FROM public.employees
                    """),
                    conn
                )

                existing_ids = set(
                    existing_df["employeeid"].astype(int)
                )

                # Filter new records
                df = df[
                    ~df["employeeid"].isin(existing_ids)
                ]

                print(
                    "Existing Records:",
                    len(existing_ids)
                )

            else:

                print("Target table does not exist.")
                print("Creating new table...")

            # Insert new records
            if df.empty:

                print("No new records to load!")

            else:

                df.to_sql(
                    name="employees",
                    con=conn,
                    schema="public",
                    if_exists="append",
                    index=False
                )

                print("New Records Loaded:", len(df))

            # Verify target table
            total_records = conn.execute(
                text("""
                    SELECT COUNT(*)
                    FROM public.employees
                """)
            ).scalar()

            print(
                "PostgreSQL Total Records:",
                total_records
            )

        print("\nPostgreSQL Load Completed Successfully!")

    except Exception as e:

        print("\nLoading Error:", e)
        raise

    finally:

        engine.dispose()
