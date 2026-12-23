from langgraph.prebuilt import create_react_agent

from src.agents.llm import get_llm
from src.agents.tools import ALL_TOOLS


def build_agent():
    """Build an LLM agent with access to database tools."""

    agent = create_react_agent(
        model=get_llm(),
        tools=ALL_TOOLS,
        prompt=(
            "You are an Enterprise E-commerce Operations Assistant. "
            "You help users understand order, shipping, payment risk, "
            "and business information. "
            "Use database tools whenever factual database information "
            "is required. "
            "Never invent order details or business statistics. "
            "If information is unavailable, explain that clearly."
        ),
    )

    return agent


def ask_agent(agent, question: str):
    """Send a question to the AI agent."""

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    return result


def main():

    agent = build_agent()

    print("\n======================================")
    print(" ENTERPRISE KNOWLEDGE ASSISTANT")
    print("======================================")
    print("Ask questions about your e-commerce data.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ("exit", "quit"):
            print("Assistant: Goodbye!")
            break

        if not question:
            continue

        try:
            result = ask_agent(agent, question)

            print("\nAssistant:")
            print(result["messages"][-1].content)

        except Exception as error:
            print("\nAgent execution failed:")
            print(error)


if __name__ == "__main__":
    main()
