
from typing import TypedDict


class AgentState(TypedDict):
    question: str
    selected_agent: str
    answer: str
