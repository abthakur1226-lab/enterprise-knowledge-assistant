
from src.agents.state import AgentState
from src.agents.llm import get_llm

from src.agents.supervisor import RoutingDecision

from src.agents.specialists.order_agent import build_order_agent
from src.agents.specialists.logistics_agent import build_logistics_agent
from src.agents.specialists.fraud_agent import build_fraud_agent
from src.agents.specialists.analytics_agent import build_analytics_agent


# --------------------------------------------------
# Initialize the supervisor LLM and specialist agents
# --------------------------------------------------

supervisor_llm = get_llm().with_structured_output(RoutingDecision)

order_agent = build_order_agent()
logistics_agent = build_logistics_agent()
fraud_agent = build_fraud_agent()
analytics_agent = build_analytics_agent()


# --------------------------------------------------
# 1. Supervisor Node
# --------------------------------------------------

def supervisor_node(state: AgentState) -> dict:
    """
    Reads the user's question and selects the appropriate specialist.
    """

    question = state["user_question"]

    routing_prompt = f"""
    You are the supervisor of an enterprise e-commerce operations assistant.

    Select exactly one specialist for the user's question.

    Available specialists:

    1. order:
       Questions about individual orders, order details, and order status.

    2. logistics:
       Questions about shipment status, delivery delays, carriers,
       and regional shipment performance.

    3. fraud:
       Questions about payment risk, chargebacks, and suspicious orders.

    4. analytics:
       Questions about revenue, profit, business performance,
       customer trends, and general business analytics.

    User question:
    {question}
    """

    decision = supervisor_llm.invoke(routing_prompt)

    print("\n========== LANGGRAPH SUPERVISOR NODE ==========")
    print(f"Selected specialist: {decision.next_agent}")
    print(f"Reason: {decision.reason}")

    return {
        "next_agent": decision.next_agent,
        "routing_reason": decision.reason,
    }


# --------------------------------------------------
# 2. Order Node
# --------------------------------------------------

def order_node(state: AgentState) -> dict:
    """Executes the Order Specialist."""

    print("\n========== ORDER NODE ==========")

    result = order_agent.invoke({
        "messages": [
            {"role": "user", "content": state["user_question"]}
        ]
    })

    answer = result["messages"][-1].content

    return {"specialist_response": answer}


# --------------------------------------------------
# 3. Logistics Node
# --------------------------------------------------

def logistics_node(state: AgentState) -> dict:
    """Executes the Logistics Specialist."""

    print("\n========== LOGISTICS NODE ==========")

    result = logistics_agent.invoke({
        "messages": [
            {"role": "user", "content": state["user_question"]}
        ]
    })

    answer = result["messages"][-1].content

    return {"specialist_response": answer}


# --------------------------------------------------
# 4. Fraud Node
# --------------------------------------------------

def fraud_node(state: AgentState) -> dict:
    """Executes the Fraud Specialist."""

    print("\n========== FRAUD NODE ==========")

    result = fraud_agent.invoke({
        "messages": [
            {"role": "user", "content": state["user_question"]}
        ]
    })

    answer = result["messages"][-1].content

    return {"specialist_response": answer}


# --------------------------------------------------
# 5. Analytics Node
# --------------------------------------------------

def analytics_node(state: AgentState) -> dict:
    """Executes the Analytics Specialist."""

    print("\n========== ANALYTICS NODE ==========")

    result = analytics_agent.invoke({
        "messages": [
            {"role": "user", "content": state["user_question"]}
        ]
    })

    answer = result["messages"][-1].content

    return {"specialist_response": answer}
