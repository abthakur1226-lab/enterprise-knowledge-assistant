
from typing import Literal

from pydantic import BaseModel, Field

from src.agents.llm import get_llm
from src.agents.specialists.order_agent import build_order_agent
from src.agents.specialists.logistics_agent import build_logistics_agent
from src.agents.specialists.fraud_agent import build_fraud_agent
from src.agents.specialists.analytics_agent import build_analytics_agent


# Step 1: Define the supervisor's routing decision
class RoutingDecision(BaseModel):
    next_agent: Literal[
        "order",
        "logistics",
        "fraud",
        "analytics",
    ] = Field(description="The specialist best suited to answer the question")

    reason: str = Field(
        description="Brief explanation for selecting this specialist"
    )


# Step 2: Initialize the supervisor LLM
supervisor_llm = get_llm().with_structured_output(RoutingDecision)


# Step 3: Build all four specialist agents
specialists = {
    "order": build_order_agent(),
    "logistics": build_logistics_agent(),
    "fraud": build_fraud_agent(),
    "analytics": build_analytics_agent(),
}


# Step 4: Route a user question to the correct specialist
def route_question(question: str) -> RoutingDecision:

    routing_prompt = f"""
    You are the Supervisor of an Enterprise E-commerce Operations Assistant.

    Select exactly one specialist for the user's question.

    Specialist responsibilities:

    order:
    Individual order details, customer information, order status.

    logistics:
    Shipment status, delivery delays, shipping performance, regions.

    fraud:
    Payment risk, chargebacks, suspicious transactions, high-risk orders.

    analytics:
    Revenue, profit, sales performance, business metrics.

    User question:
    {question}
    """

    decision = supervisor_llm.invoke(routing_prompt)

    return decision


# Step 5: Execute the selected specialist
def run_supervisor(question: str):

    decision = route_question(question)

    print("\n========== SUPERVISOR ==========")
    print("Selected specialist:", decision.next_agent)
    print("Reason:", decision.reason)

    selected_agent = specialists[decision.next_agent]

    result = selected_agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\n========== SPECIALIST EXECUTION ==========")

    for message in result["messages"]:

        for tool_call in getattr(message, "tool_calls", []):
            print("Tool selected:", tool_call["name"])
            print("Arguments:", tool_call["args"])

        if message.type == "tool":
            print("Tool executed:", message.name)
            print("Tool result:", message.content)

    answer = result["messages"][-1].content

    print("\n========== FINAL ANSWER ==========")
    print(answer)

    return answer


# Step 6: Interactive application
def main():

    print("\n======================================")
    print(" ENTERPRISE MULTI-AGENT ASSISTANT")
    print("======================================")
    print("Ask a question about your e-commerce data.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ("exit", "quit"):
            print("Assistant: Goodbye!")
            break

        if not question:
            continue

        try:
            run_supervisor(question)

        except Exception as error:
            print("\nSupervisor execution failed:")
            print(type(error).__name__, ":", error)


if __name__ == "__main__":
    main()
