
from src.agents.specialists.order_agent import build_order_agent
from src.agents.specialists.logistics_agent import build_logistics_agent
from src.agents.specialists.fraud_agent import build_fraud_agent
from src.agents.specialists.analytics_agent import build_analytics_agent


def ask(agent, question):

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return result["messages"][-1].content


def main():

    agents = [
        (
            "ORDER",
            build_order_agent(),
            "Find details for order YOUR_ORDER_ID"
        ),
        (
            "LOGISTICS",
            build_logistics_agent(),
            "Which regions have the most delayed shipments?"
        ),
        (
            "FRAUD",
            build_fraud_agent(),
            "Show five high-risk orders."
        ),
        (
            "ANALYTICS",
            build_analytics_agent(),
            "Summarize shipment performance."
        ),
    ]

    for name, agent, question in agents:

        print(f"\n===== {name} AGENT =====")
        print(ask(agent, question))


if __name__ == "__main__":
    main()
