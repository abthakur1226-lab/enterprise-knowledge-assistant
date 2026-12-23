
from src.agents.tools import (
    get_shipment_summary,
    get_order_details,
    get_delayed_shipments_by_region,
    get_high_risk_orders,
)


def main():

    print("\n1. SHIPMENT SUMMARY")
    print("===================")
    print(get_shipment_summary.invoke({}))

    print("\n2. ORDER DETAILS")
    print("================")
    print(
        get_order_details.invoke({
            "order_id": "ORD-100003"
        })
    )

    print("\n3. DELAYED SHIPMENTS BY REGION")
    print("==============================")
    print(get_delayed_shipments_by_region.invoke({}))

    print("\n4. HIGH-RISK ORDERS")
    print("===================")
    print(
        get_high_risk_orders.invoke({
            "limit": 5
        })
    )


if __name__ == "__main__":
    main()
