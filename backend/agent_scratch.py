# agent_scratch.py - simple tool-calling agent built with plain Python + Groq
import json
import os
from dotenv import load_dotenv
from groq import Groq
from tools import search_notes

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_notes",
            "description": "Search the student's PDF notes for a topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "What to search for"}
                },
                "required": ["query"],
            },
        },
    }
]


def run_agent(question: str):
    messages = [
        {"role": "system", "content": "You are a helpful study assistant. Use search_notes for questions about the student's notes."},
        {"role": "user", "content": question},
    ]

    for _ in range(5):
        resp = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        msg = resp.choices[0].message

        if not msg.tool_calls:
            return msg.content

        messages.append(msg)
        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)
            print(f"  🛠  {tc.function.name}({args})")
            result = search_notes(**args)
            messages.append({
                "role": "tool",
                "tool_call_id": tc.id,
                "content": result,
            })

    return "Stopped after max steps."


if __name__ == "__main__":
    q = input("Ask the scratch agent: ")
    print("\nAnswer:\n", run_agent(q))
