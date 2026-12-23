
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import ALL_TOOLS


def build_order_agent():

    return create_react_agent(
        model=get_llm(),
        tools=ALL_TOOLS,
        prompt=(
            "You are an Order Management Specialist. "
            "Answer questions about individual orders, "
            "customers, order details, and order status. "
            "Use database tools for factual information. "
            "Never invent order information."
        ),
    )
