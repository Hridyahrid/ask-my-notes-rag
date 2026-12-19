# Ask My Notes — Full-Stack RAG Document Q&A

A full-stack Retrieval-Augmented Generation (RAG) web application that lets users upload PDF notes and ask natural-language questions grounded strictly in their documents, returning answers with source file names and page numbers.

## Features
- **Grounded Q&A (`temperature=0`):** Answers strictly from indexed PDFs and replies `"Not found in your notes."` when information is missing rather than hallucinating.
- **Page-Level Citations:** Displays exact source filenames and page numbers under every matched answer.
- **Live PDF Upload (`📎 PDF`):** Upload new PDFs directly from the browser to chunk, embed, and index them on the fly.

## Tech Stack
- **Frontend:** React, Vite, CSS
- **Backend:** FastAPI, Uvicorn, `pypdf`, `python-multipart`
- **Vector Database:** ChromaDB (`PersistentClient`)
- **LLM Inference:** Groq API (`openai/gpt-oss-120b`)

## Local Setup & Run

### 1. Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

---

## Live Voice Tutor (Gemini Live)

Real-time bidirectional voice tutoring powered by **Gemini 2.5 Flash Native Audio** over WebSockets, with tool calling into your uploaded PDF notes.

### New Files
| File | Purpose |
|---|---|
| `backend/live_config.py` | Shared Gemini Live client (`v1alpha`), model config, `search_notes` tool declaration, and tool-response handler |
| `backend/voice.py` | FastAPI WebSocket endpoint (`/ws/voice`) streaming mic audio to Gemini and returning audio + transcripts |
| `backend/voice_agent.py` | Standalone terminal-based live voice tutor (uses PyAudio) |
| `frontend/public/mic-processor.js` | `AudioWorklet` processor capturing 16 kHz PCM microphone audio |
| `frontend/src/Voice.jsx` | React component for live mic streaming, 24 kHz audio playback, and grouped per-speaker transcripts |

---

## Agents & CrewAI

Multiple agent implementations built on top of `backend/tools.py` (`search_notes`) to query your uploaded PDF notes.

### New Files
| File | Framework | Run Command |
|---|---|---|
| `backend/tools.py` | Shared tool | *(imported by agents & voice)* |
| `backend/agent_scratch.py` | Plain Python + Groq | `python agent_scratch.py` |
| `backend/agent_langchain.py` | LangChain + Groq | `python agent_langchain.py` |
| `backend/agent_graph.py` | LangGraph + Groq | `python agent_graph.py` |
| `crew/study_crew.py` | CrewAI | `python crew/study_crew.py` |
| `crew/study_plan.md` | Output | Generated study plan |

### Additional Setup
1. Add your Gemini API key to `backend/.env`:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here

