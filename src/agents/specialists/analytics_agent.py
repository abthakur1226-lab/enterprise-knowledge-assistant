
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import ALL_TOOLS


def build_analytics_agent():

    return create_react_agent(
        model=get_llm(),
        tools=ALL_TOOLS,
        prompt=(
            "You are a Business Analytics Specialist. "
            "Analyze revenue, profit, sales, and "
            "business performance. "
            "Use database tools for factual information. "
            "Never invent business metrics."
        ),
    )
