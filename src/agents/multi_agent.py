
from langgraph.graph import StateGraph, START, END

from src.agents.state import AgentState
from src.agents.supervisor import route_question

from src.agents.specialists.order_agent import build_order_agent
from src.agents.specialists.logistics_agent import build_logistics_agent
from src.agents.specialists.fraud_agent import build_fraud_agent
from src.agents.specialists.analytics_agent import build_analytics_agent


order_agent = build_order_agent()
logistics_agent = build_logistics_agent()
fraud_agent = build_fraud_agent()
analytics_agent = build_analytics_agent()


def supervisor_node(state: AgentState):

    selected = route_question(state["question"])

    print(f"\nSupervisor selected: {selected}")

    return {
        "selected_agent": selected
    }


def run_order_agent(state: AgentState):

    result = order_agent.invoke({
        "messages": [
            {"role": "user", "content": state["question"]}
        ]
    })

    return {"answer": result["messages"][-1].content}


def run_logistics_agent(state: AgentState):

    result = logistics_agent.invoke({
        "messages": [
            {"role": "user", "content": state["question"]}
        ]
    })

    return {"answer": result["messages"][-1].content}


def run_fraud_agent(state: AgentState):

    result = fraud_agent.invoke({
        "messages": [
            {"role": "user", "content": state["question"]}
        ]
    })

    return {"answer": result["messages"][-1].content}


def run_analytics_agent(state: AgentState):

    result = analytics_agent.invoke({
        "messages": [
            {"role": "user", "content": state["question"]}
        ]
    })

    return {"answer": result["messages"][-1].content}


def choose_agent(state: AgentState):

    return state["selected_agent"]


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("order", run_order_agent)
    graph.add_node("logistics", run_logistics_agent)
    graph.add_node("fraud", run_fraud_agent)
    graph.add_node("analytics", run_analytics_agent)

    graph.add_edge(START, "supervisor")

    graph.add_conditional_edges(
        "supervisor",
        choose_agent,
        {
            "order": "order",
            "logistics": "logistics",
            "fraud": "fraud",
            "analytics": "analytics",
        },
    )

    graph.add_edge("order", END)
    graph.add_edge("logistics", END)
    graph.add_edge("fraud", END)
    graph.add_edge("analytics", END)

    return graph.compile()


def main():

    app = build_graph()

    print("Enterprise Multi-Agent Assistant")
    print("Type exit to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ("exit", "quit"):
            break

        if not question:
            continue

        result = app.invoke({
            "question": question,
            "selected_agent": "",
            "answer": "",
        })

        print("\nAssistant:")
        print(result["answer"])


if __name__ == "__main__":
    main()
