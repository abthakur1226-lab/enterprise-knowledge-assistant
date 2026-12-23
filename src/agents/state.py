from typing import TypedDict


class AgentState(TypedDict):
    """Shared state used by all agents."""

    messages: list
    next_agent: str
    user_question: str
    specialist_response: str
