
import sqlite3
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]

DATABASE_PATH = (
    ROOT_DIR / "data" / "processed" / "enterprise.db"
)


def main():

    with sqlite3.connect(DATABASE_PATH) as connection:

        print("\n========== BUSINESS SQL QUERIES ==========")

        # Query 1: Total orders.
        result = connection.execute("""
            SELECT COUNT(*)
            FROM orders
        """).fetchone()

        print("\nTotal orders:", result[0])

        # Query 2: Shipment status.
        results = connection.execute("""
            SELECT shipment_status, COUNT(*)
            FROM orders
            GROUP BY shipment_status
            ORDER BY COUNT(*) DESC
        """).fetchall()

        print("\nShipment summary:")

        for row in results:
            print(row)

        # Query 3: High-risk payments.
        results = connection.execute("""
            SELECT order_id, payment_risk_score, is_chargeback
            FROM orders
            WHERE payment_risk_score >= 0.80
            ORDER BY payment_risk_score DESC
            LIMIT 10
        """).fetchall()

        print("\nHigh-risk orders:")

        for row in results:
            print(row)

        # Query 4: Regional profitability.
        results = connection.execute("""
            SELECT
                region,
                ROUND(SUM(net_profit_usd), 2) AS total_profit
            FROM orders
            GROUP BY region
            ORDER BY total_profit DESC
        """).fetchall()

        print("\nRegional profitability:")

        for row in results:
            print(row)


if __name__ == "__main__":
    main()
