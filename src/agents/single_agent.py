
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from src.agents.tools import ALL_TOOLS


load_dotenv()


def build_agent():

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
    )

    agent = create_react_agent(
        model=llm,
        tools=ALL_TOOLS,
        prompt=(
            "You are an Enterprise E-commerce Operations Assistant. "
            "Answer questions using the available database tools. "
            "Never invent order information or business statistics. "
            "If the tools do not provide the requested information, "
            "explain that clearly."
        ),
    )

    return agent


def main():

    agent = build_agent()

    print("Enterprise Knowledge Assistant")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not question:
            continue

        result = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        })

        answer = result["messages"][-1]

        print("\nAssistant:", answer.content)


if __name__ == "__main__":
    main()
