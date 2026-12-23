
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# Load environment variables from .env
load_dotenv()


def get_llm():
    """Create and return the OpenAI chat model."""

    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        timeout=30,
        max_retries=2,
    )
