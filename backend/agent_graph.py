# agent_graph.py - tool-calling agent built with LangGraph + Groq
import os
from typing import Annotated, TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import AnyMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from tools import search_notes

load_dotenv()


@tool
def search_notes_tool(query: str) -> str:
    """Search the student's PDF notes for a topic."""
    return search_notes(query)


class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
).bind_tools([search_notes_tool])


def assistant(state: State):
    return {"messages": [llm.invoke(state["messages"])]}


builder = StateGraph(State)
builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode([search_notes_tool]))
builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", tools_condition)
builder.add_edge("tools", "assistant")
graph = builder.compile()


if __name__ == "__main__":
    q = input("Ask the LangGraph agent: ")
    result = graph.invoke({"messages": [("user", q)]})
    print("\nAnswer:\n", result["messages"][-1].content)
