
import pandas as pd

from src.ingestion.validate_data import validate_dataset
from src.ingestion.ingest import transform_data


def make_valid_df():

    row = {
        "order_id": "ORD-1",
        "order_timestamp": "2025-01-01 10:00:00",
        "customer_id": "CUST-1",
        "customer_tier": "Gold",
        "region": "APAC",
        "country": "India",
        "sales_channel": "Web",
        "sku_id": "SKU-1",
        "product_category": "Electronics",
        "unit_cost_usd": 10.0,
        "unit_price_usd": 20.0,
        "quantity": 2,
        "discount_pct": 0.05,
        "shipping_cost_usd": 5.0,
        "gross_revenue_usd": 38.0,
        "net_profit_usd": 13.0,
        "warehouse_id": "WH-1",
        "carrier": "UPS Ground",
        "promised_delivery_days": 3,
        "actual_delivery_days": 3.0,
        "shipment_status": "Delivered",
        "return_reason": None,
        "payment_method": "Credit Card",
        "payment_risk_score": 0.1,
        "is_chargeback": 0,
        "support_ticket_opened": 0,
        "csat_score": 5.0,
        "customer_feedback_text": None,
    }

    return pd.DataFrame([row])


def test_valid_dataset():

    df = make_valid_df()

    assert validate_dataset(df) == []


def test_duplicate_order_rejected():

    df = make_valid_df()

    duplicate = pd.concat(
        [df, df],
        ignore_index=True
    )

    errors = validate_dataset(duplicate)

    assert any("Duplicate order IDs" in error for error in errors)


def test_transformation_preserves_optional_nulls():

    df = make_valid_df()

    df.loc[0, "actual_delivery_days"] = None
    df.loc[0, "csat_score"] = None

    transformed = transform_data(df)

    assert transformed.loc[0, "actual_delivery_days"] is None
    assert transformed.loc[0, "csat_score"] is None
