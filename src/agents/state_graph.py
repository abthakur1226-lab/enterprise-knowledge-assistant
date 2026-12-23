
from langgraph.graph import StateGraph, START, END

from src.agents.state import AgentState

from src.agents.graph_nodes import (
    supervisor_node,
    order_node,
    logistics_node,
    fraud_node,
    analytics_node,
)


# --------------------------------------------------
# 1. Routing Function
# --------------------------------------------------

def route_to_specialist(state: AgentState) -> str:
    """
    Reads the supervisor's decision and returns
    the name of the specialist node to execute.
    """

    next_agent = state["next_agent"]

    valid_agents = {
        "order",
        "logistics",
        "fraud",
        "analytics",
    }

    if next_agent not in valid_agents:
        raise ValueError(f"Invalid specialist selected: {next_agent}")

    return next_agent


# --------------------------------------------------
# 2. Build the LangGraph Workflow
# --------------------------------------------------

def build_state_graph():

    # Create graph builder with shared state
    builder = StateGraph(AgentState)

    # Register nodes
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("order", order_node)
    builder.add_node("logistics", logistics_node)
    builder.add_node("fraud", fraud_node)
    builder.add_node("analytics", analytics_node)

    # Entry point
    builder.add_edge(START, "supervisor")

    # Conditional routing from supervisor
    builder.add_conditional_edges(
        "supervisor",
        route_to_specialist,
        {
            "order": "order",
            "logistics": "logistics",
            "fraud": "fraud",
            "analytics": "analytics",
        },
    )

    # Each specialist finishes the workflow
    builder.add_edge("order", END)
    builder.add_edge("logistics", END)
    builder.add_edge("fraud", END)
    builder.add_edge("analytics", END)

    # Compile the graph
    graph = builder.compile()

    return graph


# --------------------------------------------------
# 3. Run the Graph
# --------------------------------------------------

def ask_state_graph(question: str) -> str:

    graph = build_state_graph()

    initial_state = {
        "user_question": question,
        "next_agent": "",
        "specialist_response": "",
        "routing_reason": "",
    }

    result = graph.invoke(initial_state)

    return result["specialist_response"]


# --------------------------------------------------
# 4. Interactive Application
# --------------------------------------------------

def main():

    print("\n======================================")
    print(" ENTERPRISE KNOWLEDGE ASSISTANT")
    print(" LangGraph Multi-Agent Workflow")
    print("======================================")

    print("Type 'exit' to stop.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = ask_state_graph(question)

            print("\n========== FINAL ANSWER ==========")
            print(answer)
            print()

        except Exception as error:
            print(f"\nWorkflow error: {error}\n")


if __name__ == "__main__":
    main()
