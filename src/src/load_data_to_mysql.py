
import pandas as pd
import pymysql
from pathlib import Path

# CSV file location
BASE_DIR = Path(__file__).resolve().parents[2]
CSV_PATH = BASE_DIR / "data" / "processed" / "sales_clean.csv"

# MySQL connection
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="Root",
    database="stockguard_ai",
    autocommit=False
)

try:
    print("Reading CSV file...")

    df = pd.read_csv(CSV_PATH)

    # Ensure correct columns and date format
    df = df[["date", "store", "item", "sales"]]
    df["date"] = pd.to_datetime(df["date"]).dt.date

    print("Total CSV records:", len(df))

    # Insert records in batches
    query = """
        INSERT INTO sales (date, store, item, sales)
        VALUES (%s, %s, %s, %s)
    """

    batch_size = 5000
    total_inserted = 0

    with connection.cursor() as cursor:
        for start in range(0, len(df), batch_size):
            batch = df.iloc[start:start + batch_size]

            records = list(batch.itertuples(index=False, name=None))

            cursor.executemany(query, records)
            connection.commit()

            total_inserted += len(records)
            print(f"Inserted: {total_inserted}/{len(df)}")

    print("Import completed successfully!")

except Exception as error:
    connection.rollback()
    print("Import failed:", error)

finally:
    connection.close()

user="root",