# RAG AI Agent Production

A small production-ready playground for Retrieval-Augmented Generation (RAG) that ties together:
* **Streamlit** for the user interface to upload PDFs and ask questions.
* **Inngest** for event-driven orchestration of ingestion and query workflows.
* **LlamaIndex** utilities for chunking documents and bridging to vector storage.
* **Qdrant** as the vector database (running locally at `http://localhost:6333` by default).
* **OpenAI** and **Ollama** embeddings (choose remote or local models).

## Project Status
- `main.py` registers an example Inngest function (`rag/ingest_pdf`) and serves it through FastAPI.
- `streamlit_app.py` already sends `rag/ingest_pdf` and `rag/query_pdf_ai` events; customize their handlers in your Inngest workflows to complete the loop.
- Document chunking and embedding helpers live in `data_loader_openai.py` and `data_loader_ollama.py`.
- `vector_db.py` exposes `build_qdrant_storage()` to work with a Qdrant collection from LlamaIndex.

## Prerequisites
- Python ≥ 3.12
- [`uv`](https://docs.astral.sh/uv/) for dependency and virtualenv management
- Qdrant running locally (Docker command below)
- Inngest CLI (for `inngest dev` during local development)
- Optional: Ollama with a local embedding model (`ollama pull nomic-embed-text`)

## Getting Started
1. **Install `uv` (first time only)**
   ```bash
   brew install uv        # macOS
   # or the official install script:
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
2. **Install project dependencies**
   ```bash
   uv sync
   ```
   This creates a managed virtual environment (`.venv/`) and installs everything from `pyproject.toml`.
3. **Configure environment variables**
   ```bash
   cp .env.example .env  # create if needed
   ```
   Populate `OPENAI_API_KEY`, `GEMINI_API_KEY`, and any other secrets. Avoid committing real keys.
4. **Start Qdrant locally**
   ```bash
   docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant
   ```
   The app expects Qdrant at `http://localhost:6333`; update `vector_db.py` if you change the address.
5. **Run the Inngest dev server**
   ```bash
   inngest dev
   ```
   This hosts the event gateway at `http://127.0.0.1:8288/v1` (configurable via `INNGEST_API_BASE`).
6. **Start the FastAPI backend (serves Inngest functions)**
   ```bash
   uv run uvicorn main:app --reload --port 8000
   ```
7. **Launch the Streamlit UI**
   ```bash
   uv run streamlit run streamlit_app.py
   ```
   Upload a PDF to trigger `rag/ingest_pdf`; submit a question to fire `rag/query_pdf_ai`.

## Implementing the Workflows
- **Document ingestion**: In your Inngest workflow, respond to `rag/ingest_pdf` events. Use the helpers in `data_loader_openai.py` or `data_loader_ollama.py` to chunk and embed PDFs, then upsert them with `build_qdrant_storage()`.
- **Question answering**: Handle `rag/query_pdf_ai` events by querying Qdrant for the top-`k` vectors, generating an answer with your model of choice, and returning structured output (`{"answer": ..., "sources": [...]}`) so the Streamlit app can display the response.

## File Tour
- `main.py` – FastAPI app with Inngest function registration.
- `streamlit_app.py` – Front-end for uploads and Q&A with Inngest event hooks.
- `vector_db.py` – Qdrant-backed `StorageContext` factory.
- `data_loader_openai.py` / `data_loader_ollama.py` – PDF chunking + embedding utilities.
- `custom_types.py` – Shared Pydantic models for ingestion/query results.
- `qdrant_storage/` – Local Qdrant state (auto-generated).

## Testing & Validation
At present there are no automated tests. Recommended next steps:
- Add unit tests for ingestion utilities (e.g., chunking, embedding mocks).
- Add integration tests that spin up an in-memory Qdrant instance for CRUD checks.
- Instrument Inngest workflows with assertions/logging for observability.

## Project Output
- _Inngest workflow (event processing)_  
  ![Inngest Workflow Run](.output/processing.png)
- _Streamlit UI – upload screen_  
  ![Streamlit Upload View](.output/output.png)
- _Inngest workflow – success confirmation_  
  ![Streamlit Success State](.output/success.png)  
  _Most of the runtime comes from the Ollama LLM call, so expect faster feedback with a hosted model or cached responses._

