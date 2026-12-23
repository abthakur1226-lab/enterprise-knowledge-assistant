
import json
from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = ROOT_DIR / "data" / "raw" / "ecommerce_multiagent_ops_25k.csv"

REPORT_DIR = ROOT_DIR / "reports"


def profile_dataset(file_path: Path = DATA_PATH) -> dict:
    """
    Inspect a CSV and generate a data profiling report.
    """

    print("\nStarting data profiling...")

    df = pd.read_csv(file_path)

    print("Dataset loaded successfully.")

    missing_values = df.isnull().sum()

    report = {
        "file_name": file_path.name,
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "duplicate_rows": int(df.duplicated().sum()),
        "columns": {},
    }

    for column in df.columns:

        report["columns"][column] = {
            "data_type": str(df[column].dtype),
            "missing_values": int(df[column].isnull().sum()),
            "unique_values": int(df[column].nunique()),
        }

    # Date range
    timestamps = pd.to_datetime(
        df["order_timestamp"],
        errors="coerce"
    )

    report["date_range"] = {
        "start": str(timestamps.min()),
        "end": str(timestamps.max()),
    }

    # Unique business entities
    report["business_entities"] = {
        "unique_orders": int(df["order_id"].nunique()),
        "unique_customers": int(df["customer_id"].nunique()),
        "unique_skus": int(df["sku_id"].nunique()),
        "unique_countries": int(df["country"].nunique()),
    }

    # Shipment distribution
    report["shipment_distribution"] = {
        str(key): int(value)
        for key, value in df["shipment_status"].value_counts().items()
    }

    # Financial summary
    report["financial_summary"] = {
        "average_unit_price": round(
            float(df["unit_price_usd"].mean()), 2
        ),
        "average_net_profit": round(
            float(df["net_profit_usd"].mean()), 2
        ),
        "total_gross_revenue": round(
            float(df["gross_revenue_usd"].sum()), 2
        ),
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Save JSON report
    report_path = REPORT_DIR / "data_profile.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    # Save missing-value report
    missing_values.to_csv(
        REPORT_DIR / "missing_values.csv",
        header=["missing_count"]
    )

    print("\n========== DATA PROFILE ==========")
    print(f"Rows: {report['total_rows']}")
    print(f"Columns: {report['total_columns']}")
    print(f"Duplicates: {report['duplicate_rows']}")
    print(f"Customers: {report['business_entities']['unique_customers']}")
    print(f"SKUs: {report['business_entities']['unique_skus']}")

    print("\nReports saved successfully.")

    return report


if __name__ == "__main__":
    profile_dataset()
