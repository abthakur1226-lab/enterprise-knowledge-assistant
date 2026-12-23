
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import get_high_risk_orders


def build_fraud_agent():

    return create_react_agent(
        model=get_llm(),
        tools=[get_high_risk_orders],
        prompt=(
            "You are a Payment Risk Analyst. "
            "Analyze payment risk scores and chargeback indicators. "
            "A high risk score does not prove fraud. "
            "Never invent payment records."
        ),
    )
