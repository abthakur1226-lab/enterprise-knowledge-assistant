
from src.agents.specialists.order_agent import build_order_agent
from src.agents.specialists.logistics_agent import build_logistics_agent
from src.agents.specialists.fraud_agent import build_fraud_agent
from src.agents.specialists.analytics_agent import build_analytics_agent


def main():

    print("\nInitializing specialist agents...\n")

    agents = {
        "Order Agent": build_order_agent(),
        "Logistics Agent": build_logistics_agent(),
        "Fraud Agent": build_fraud_agent(),
        "Analytics Agent": build_analytics_agent(),
    }

    for name, agent in agents.items():
        print(f"{name}: Initialized successfully")

    print("\nAll four specialist agents are ready!")


if __name__ == "__main__":
    main()
