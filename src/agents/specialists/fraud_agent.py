
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import ALL_TOOLS


def build_fraud_agent():

    return create_react_agent(
        model=get_llm(),
        tools=ALL_TOOLS,
        prompt=(
            "You are a Payment Fraud Specialist. "
            "Analyze payment risk scores, chargebacks, "
            "and high-risk orders. "
            "Use database tools for factual information. "
            "Do not claim that an order is fraudulent "
            "based on risk score alone."
        ),
    )
