# agent_langchain.py - tool-calling agent built with LangChain + Groq
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent
from tools import search_notes

load_dotenv()


@tool
def search_notes_tool(query: str) -> str:
    """Search the student's PDF notes for a topic."""
    return search_notes(query)


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

agent = create_agent(
    model=llm,
    tools=[search_notes_tool],
    system_prompt="You are a helpful study assistant. Use search_notes_tool for questions about the student's notes.",
)


if __name__ == "__main__":
    q = input("Ask the LangChain agent: ")
    result = agent.invoke({"messages": [("user", q)]})
    print("\nAnswer:\n", result["messages"][-1].content)
