
from typing import Literal

from pydantic import BaseModel, Field

from src.agents.llm import get_llm


class RoutingDecision(BaseModel):
    """The specialist selected by the supervisor."""

    next_agent: Literal[
        "order",
        "logistics",
        "fraud",
        "analytics",
    ] = Field(description="The specialist that should handle the question")


def build_supervisor():

    llm = get_llm()

    return llm.with_structured_output(RoutingDecision)


def route_question(question: str) -> str:

    supervisor = build_supervisor()

    decision = supervisor.invoke(
        "Choose the best specialist for this request:\n" + question
    )

    return decision.next_agent


if __name__ == "__main__":

    questions = [
        "Find details for order ORD-123",
        "Which regions have delayed shipments?",
        "Show high-risk payment orders",
        "Analyze overall business performance",
    ]

    for question in questions:

        specialist = route_question(question)

        print(f"\nQuestion: {question}")
        print(f"Selected specialist: {specialist}")
