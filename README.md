# Ask My Notes — Full-Stack RAG Document Q&A

A full-stack Retrieval-Augmented Generation (RAG) web application that lets users upload PDF notes and ask natural-language questions grounded strictly in their documents, returning answers with source filenames and page numbers.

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
