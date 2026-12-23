
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import ALL_TOOLS


def build_analytics_agent():

    return create_react_agent(
        model=get_llm(),
        tools=ALL_TOOLS,
        prompt=(
            "You are a Business Analytics Specialist. "
            "Answer business questions using available database tools. "
            "Distinguish retrieved facts from possible explanations."
        ),
    )
