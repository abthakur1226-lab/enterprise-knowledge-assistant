
from typing import TypedDict


class AgentState(TypedDict):
    # Original question from the user
    user_question: str

    # Specialist selected by the supervisor
    next_agent: str

    # Final response returned by the specialist
    specialist_response: str

    # Explanation for why the supervisor selected this specialist
    routing_reason: str
