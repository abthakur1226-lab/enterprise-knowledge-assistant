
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
            "If information is unavailable, explain that clearly. "
            "Base database answers on the actual tool results."
        ),
    )

    return agent


def ask_agent(agent, question):
    """Run a question and display the agent execution trace."""

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\n========== AGENT EXECUTION TRACE ==========")

    tool_was_called = False

    for message in result["messages"]:

        # Show tools selected by the LLM
        tool_calls = getattr(message, "tool_calls", [])

        for tool_call in tool_calls:
            tool_was_called = True

            print("\nTool selected:", tool_call["name"])
            print("Arguments:", tool_call["args"])

        # Show actual database tool output
        if message.type == "tool":
            print("\nTool executed:", message.name)
            print("Tool result:", message.content)

    if not tool_was_called:
        print("\nNo tool calls were detected in this execution.")

    print("\n========== END EXECUTION TRACE ==========")

    # Return the result so main() can use it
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
            print(type(error).__name__, ":", error)


if __name__ == "__main__":
    main()
