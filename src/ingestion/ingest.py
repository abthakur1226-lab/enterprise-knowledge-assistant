
import sqlite3
from pathlib import Path

import pandas as pd

from src.ingestion.validate_data import validate_dataset


ROOT_DIR = Path(__file__).resolve().parents[2]

CSV_PATH = ROOT_DIR / "data" / "raw" / "ecommerce_multiagent_ops_25k.csv"

DATABASE_DIR = ROOT_DIR / "data" / "processed"

DATABASE_PATH = DATABASE_DIR / "enterprise.db"


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert source data into consistent database-ready types.
    """

    df = df.copy()

    # Convert timestamp into a standard datetime representation.
    df["order_timestamp"] = pd.to_datetime(
        df["order_timestamp"],
        errors="raise"
    ).dt.strftime("%Y-%m-%d %H:%M:%S")

    # Ensure numerical fields are numeric.
    numeric_columns = [
        "unit_cost_usd",
        "unit_price_usd",
        "quantity",
        "discount_pct",
        "shipping_cost_usd",
        "gross_revenue_usd",
        "net_profit_usd",
        "promised_delivery_days",
        "actual_delivery_days",
        "payment_risk_score",
        "is_chargeback",
        "support_ticket_opened",
        "csat_score",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="raise"
        )

    # Preserve optional missing values as NULL.
    df = df.astype(object).where(pd.notna(df), None)

    return df


def load_to_database(df: pd.DataFrame) -> None:
    """
    Load validated data into SQLite.

    This is a full-refresh operation:
    every successful run replaces the orders snapshot.
    """

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_PATH) as connection:

        df.to_sql(
            name="orders",
            con=connection,
            if_exists="replace",
            index=False,
            chunksize=1000,
        )

        # Indexes improve common query performance.
        connection.execute(
            "CREATE UNIQUE INDEX idx_order_id ON orders(order_id)"
        )

        connection.execute(
            "CREATE INDEX idx_customer_id ON orders(customer_id)"
        )

        connection.execute(
            "CREATE INDEX idx_shipment_status ON orders(shipment_status)"
        )

        connection.execute(
            "CREATE INDEX idx_order_timestamp ON orders(order_timestamp)"
        )

        connection.commit()


def verify_database() -> None:
    """
    Verify that all expected records were loaded.
    """

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM orders")

        total_records = cursor.fetchone()[0]

        cursor.execute("""
            SELECT shipment_status, COUNT(*)
            FROM orders
            GROUP BY shipment_status
            ORDER BY shipment_status
        """)

        shipment_summary = cursor.fetchall()

        print("\n========== DATABASE VERIFICATION ==========")

        print(f"Records loaded: {total_records}")

        print("\nShipment distribution:")

        for status, count in shipment_summary:
            print(f"{status}: {count}")

        if total_records != 25000:
            raise ValueError(
                f"Expected 25000 rows, found {total_records}"
            )


def run_pipeline():

    print("\nStarting ingestion pipeline...")

    # Step 1: Read source.
    df = pd.read_csv(CSV_PATH)

    print(f"Source records: {len(df)}")

    # Step 2: Validate.
    errors = validate_dataset(df)

    if errors:
        raise ValueError(
            "Ingestion stopped because validation failed: "
            + "; ".join(errors)
        )

    print("Data validation successful.")

    # Step 3: Transform.
    transformed_df = transform_data(df)

    print("Data transformation successful.")

    # Step 4: Load.
    load_to_database(transformed_df)

    print("Database loading successful.")

    # Step 5: Verify.
    verify_database()

    print("\nINGESTION PIPELINE COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    run_pipeline()
