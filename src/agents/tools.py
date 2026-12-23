
import sqlite3
from pathlib import Path

from langchain_core.tools import tool


ROOT_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = ROOT_DIR / "data" / "processed" / "enterprise.db"


def execute_query(query: str, parameters: tuple = ()) -> list:
    """Execute a read-only SQL query and return its rows."""

    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_PATH}"
        )

    with sqlite3.connect(
        f"file:{DATABASE_PATH.as_posix()}?mode=ro",
        uri=True,
    ) as connection:
        return connection.execute(query, parameters).fetchall()


@tool
def get_shipment_summary() -> str:
    """Get the number of orders in each shipment status."""

    query = """
        SELECT shipment_status, COUNT(*) AS total_orders
        FROM orders
        GROUP BY shipment_status
        ORDER BY total_orders DESC
    """

    rows = execute_query(query)

    return "\n".join(
        f"{status}: {count} orders"
        for status, count in rows
    )


@tool
def get_order_details(order_id: str) -> str:
    """Find the details of a specific order using its order ID."""

    query = """
        SELECT
            order_id,
            customer_id,
            region,
            product_category,
            gross_revenue_usd,
            net_profit_usd,
            shipment_status,
            payment_risk_score
        FROM orders
        WHERE order_id = ?
    """

    rows = execute_query(query, (order_id,))

    if not rows:
        return f"No order found with ID {order_id}."

    columns = [
        "Order ID",
        "Customer ID",
        "Region",
        "Product Category",
        "Gross Revenue",
        "Net Profit",
        "Shipment Status",
        "Payment Risk Score",
    ]

    return "\n".join(
        f"{column}: {value}"
        for column, value in zip(columns, rows[0])
    )


@tool
def get_delayed_shipments_by_region() -> str:
    """Get delayed shipment counts grouped by region."""

    query = """
        SELECT
            region,
            COUNT(*) AS delayed_orders
        FROM orders
        WHERE shipment_status = 'Delayed'
        GROUP BY region
        ORDER BY delayed_orders DESC
    """

    rows = execute_query(query)

    return "\n".join(
        f"{region}: {count} delayed orders"
        for region, count in rows
    )


@tool
def get_delayed_shipments_total() -> str:
    """Get the exact total number of delayed shipments from the database."""

    query = """
        SELECT COUNT(*)
        FROM orders
        WHERE shipment_status = 'Delayed'
    """

    rows = execute_query(query)
    total = rows[0][0]

    return f"Total delayed shipments: {total}"


@tool
def get_high_risk_orders(limit: int = 10) -> str:
    """Get orders with high payment risk scores, highest risk first."""

    limit = max(1, min(limit, 50))

    query = """
        SELECT
            order_id,
            payment_method,
            payment_risk_score,
            is_chargeback,
            region
        FROM orders
        WHERE payment_risk_score >= 0.80
        ORDER BY payment_risk_score DESC
        LIMIT ?
    """

    rows = execute_query(query, (limit,))

    if not rows:
        return "No high-risk orders found."

    return "\n".join(
        f"Order: {order_id} | "
        f"Payment: {payment_method} | "
        f"Risk: {risk_score} | "
        f"Chargeback: {chargeback} | "
        f"Region: {region}"
        for order_id, payment_method, risk_score, chargeback, region in rows
    )


ALL_TOOLS = [
    get_shipment_summary,
    get_order_details,
    get_delayed_shipments_by_region,
    get_delayed_shipments_total,
    get_high_risk_orders,
]
