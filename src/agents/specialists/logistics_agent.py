
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import ALL_TOOLS


def build_logistics_agent():

    return create_react_agent(
        model=get_llm(),
        tools=ALL_TOOLS,
        prompt=(
            "You are a Logistics Specialist. "
            "Answer questions about shipments, "
            "delays, delivery performance, and regions. "
            "Use database tools for factual information. "
            "Never invent shipping statistics."
        ),
    )
