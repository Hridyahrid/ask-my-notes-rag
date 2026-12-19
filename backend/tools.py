# tools.py - shared tools used by your voice and agent scripts
import json
import urllib.request


def search_notes(query: str) -> str:
    """Search the student's PDF notes via the local backend."""
    body = json.dumps({"question": query}).encode()
    request = urllib.request.Request(
        "http://localhost:8000/ask",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.loads(response.read())
        answer = data.get("answer", "")
        sources = data.get("sources", [])
        if sources:
            refs = ", ".join({f"{s['source']} p.{s['page']}" for s in sources})
            return f"{answer}\n(Sources: {refs})"
        return answer
