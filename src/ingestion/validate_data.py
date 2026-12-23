
from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = ROOT_DIR / "data" / "raw" / "ecommerce_multiagent_ops_25k.csv"


EXPECTED_COLUMNS = {
    "order_id",
    "order_timestamp",
    "customer_id",
    "customer_tier",
    "region",
    "country",
    "sales_channel",
    "sku_id",
    "product_category",
    "unit_cost_usd",
    "unit_price_usd",
    "quantity",
    "discount_pct",
    "shipping_cost_usd",
    "gross_revenue_usd",
    "net_profit_usd",
    "warehouse_id",
    "carrier",
    "promised_delivery_days",
    "actual_delivery_days",
    "shipment_status",
    "return_reason",
    "payment_method",
    "payment_risk_score",
    "is_chargeback",
    "support_ticket_opened",
    "csat_score",
    "customer_feedback_text",
}


def validate_dataset(df: pd.DataFrame) -> list[str]:

    errors = []

    # 1. Schema validation
    missing_columns = EXPECTED_COLUMNS - set(df.columns)

    if missing_columns:
        errors.append(
            f"Missing columns: {sorted(missing_columns)}"
        )

    if missing_columns:
        return errors

    # 2. Empty dataset
    if df.empty:
        errors.append("Dataset is empty.")
        return errors

    # 3. Order ID validation
    if df["order_id"].isnull().any():
        errors.append("Order IDs cannot be missing.")

    if df["order_id"].duplicated().any():
        errors.append("Duplicate order IDs detected.")

    # 4. Timestamp validation
    timestamps = pd.to_datetime(
        df["order_timestamp"],
        errors="coerce"
    )

    if timestamps.isnull().any():
        errors.append("Invalid order timestamps detected.")

    # 5. Positive quantity
    if (df["quantity"] <= 0).any():
        errors.append("Quantity must be greater than zero.")

    # 6. Financial validation
    financial_columns = [
        "unit_cost_usd",
        "unit_price_usd",
        "shipping_cost_usd",
        "gross_revenue_usd",
    ]

    for column in financial_columns:
        if (df[column] < 0).any():
            errors.append(
                f"Negative values detected in {column}."
            )

    # 7. Discount validation
    if not df["discount_pct"].between(0, 1).all():
        errors.append("Discount must be between 0 and 1.")

    # 8. Payment risk validation
    if not df["payment_risk_score"].between(0, 1).all():
        errors.append("Payment risk must be between 0 and 1.")

    # 9. CSAT validation
    csat = df["csat_score"].dropna()

    if not csat.between(1, 5).all():
        errors.append("CSAT must be between 1 and 5.")

    # 10. Binary flag validation
    for column in ["is_chargeback", "support_ticket_opened"]:

        if not df[column].isin([0, 1]).all():
            errors.append(
                f"{column} must contain only 0 or 1."
            )

    # 11. Shipment status validation
    allowed_statuses = {
        "Delivered",
        "Delayed",
        "Returned",
        "Lost",
        "In Transit",
    }

    invalid_statuses = set(
        df["shipment_status"].dropna().unique()
    ) - allowed_statuses

    if invalid_statuses:
        errors.append(
            f"Invalid shipment statuses: {invalid_statuses}"
        )

    # 12. Delivery validation
    delivery = df["actual_delivery_days"].dropna()

    if (delivery <= 0).any():
        errors.append("Actual delivery days must be positive.")

    # 13. Returned order business rule
    returned = df["shipment_status"] == "Returned"

    if df.loc[returned, "return_reason"].isnull().any():
        errors.append(
            "Returned orders must have a return reason."
        )

    if (
        df.loc[~returned, "return_reason"].notnull().any()
    ):
        errors.append(
            "Non-returned orders should not have return reasons."
        )

    return errors


def main():

    df = pd.read_csv(DATA_PATH)

    errors = validate_dataset(df)

    print("\n========== VALIDATION REPORT ==========")

    if errors:
        for error in errors:
            print("FAILED:", error)

        raise ValueError(
            "Data validation failed. Fix the errors before ingestion."
        )

    print("All data validation checks passed.")
    print(f"Validated records: {len(df)}")


if __name__ == "__main__":
    main()
