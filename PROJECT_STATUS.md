# Project Status – RAG Pilot (Current Sprint)

This document summarizes what’s working today, what changed in this sprint, and what’s next. It’s intended for engineers, PMs, and stakeholders who want a quick, accurate view of the system.

## What’s Working Now
- LangGraph orchestration service (FastAPI) at `http://localhost:8080`
  - Endpoint: `POST /orchestrate` to plan → use memory → execute tools → update memory
  - Uses OpenRouter for LLM planning (`OPENROUTER_API_KEY`)
- Mem0 memory service (FastAPI) at `http://localhost:8000`
  - Endpoints: `POST /add`, `POST /search`, `GET /memories`
  - Persistence via Chroma DB volume; data survives container restarts
  - Embeddings run locally via Ollama (`OLLAMA_HOST=http://host.docker.internal:11434`)
- GPTme tool service + Demo UI at `http://localhost:8090`
  - API: `POST /execute` (supports execute_task + create_file)
  - Web UI (browser): health check, orchestrate demo, memory add + read

## Key Changes This Sprint
- Rewired memory to be real and persistent:
  - Fixed Mem0 embedding provider (local Ollama) to avoid API shape mismatches
  - Verified writes and reads; confirmed persistence across restarts
- Added GPTme HTTP service and integrated with LangGraph:
  - LangGraph `executor` now calls GPTme; falls back to simulation if unavailable
  - End-to-end file creation demo through the orchestrator
- Delivered a browser-based demo UI:
  - Anyone can run the demo without PowerShell scripts
- Documentation + scripts:
  - `USER-MANUAL.md`, `rag_system_reference_guide.md`
  - `scripts/health_check.ps1`, `scripts/demo_orchestrate.ps1`, `scripts/demo_memory.ps1`, `scripts/demo_walkthrough.ps1`

## How to Run (Developer quick start)
- Set key (PowerShell):
  - `$Env:OPENROUTER_API_KEY = "<your-openrouter-key>"`
- Start stack:
  - `docker compose -f GPTme/docker-compose.yml up -d mem0 langgraph gptme`
- Demo UI: open `http://localhost:8090`
- Orchestration API test:
  - `Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8080/orchestrate' -Body (@{ task='create a file called demo.txt with current timestamp and system info'; user_id='demo' } | ConvertTo-Json)`

## Known Gaps / Next Work
- Expand GPTme actions beyond file create (safe shell, file read/list, web fetch)
- Add run history and file viewer in the UI
- Knowledge base integration (document upload/connectors)
- Optional: switch embeds to provider of choice (HF Inference/Bedrock) via config
- Hardening: secrets management, auth, and guardrails before broader release

## Repo Pointers
- Compose: `GPTme/docker-compose.yml`
- Services:
  - LangGraph: `LangGraph/orchestrator.py`, `LangGraph/config.py`
  - Mem0: `mem0/mem0_server.py`, `mem0/config.py`
  - GPTme: `GPTme/server.py`
- Docs:
  - User manual: `USER-MANUAL.md`
  - Runbooks: `rag_system_reference_guide.md`

