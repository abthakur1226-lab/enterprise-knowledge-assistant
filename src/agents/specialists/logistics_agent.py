
from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import (
    get_shipment_summary,
    get_delayed_shipments_by_region,
)


def build_logistics_agent():

    return create_react_agent(
        model=get_llm(),
        tools=[
            get_shipment_summary,
            get_delayed_shipments_by_region,
        ],
        prompt=(
            "You are a Logistics Specialist. "
            "Analyze shipment statuses and delivery delays. "
            "Use database results for factual answers."
        ),
    )
