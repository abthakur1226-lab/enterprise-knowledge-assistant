
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import get_order_details


def build_order_agent():

    return create_react_agent(
        model=get_llm(),
        tools=[get_order_details],
        prompt=(
            "You are an Order Management Specialist. "
            "Answer questions about individual orders. "
            "Use database tools for order information. "
            "Never invent order records."
        ),
    )
