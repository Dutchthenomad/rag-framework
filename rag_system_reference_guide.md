# RAG Framework System Reference Guide

## 📍 Current System Status (Updated)

### ✅ **WORKING COMPONENTS**
- **Mem0 Memory**: Real persistence with local Ollama embeddings
- **LangGraph Orchestration**: Multi-agent workflows operational  
- **Docker Infrastructure**: Healthy service communication

### 🔄 **IN PROGRESS**
- **GPTme Tool Execution**: Simulated → Real (next implementation)

### 🎯 **TARGET ARCHITECTURE: Moderate Local-First**
- **Local Models**: Primary for embeddings, code generation, routine tasks
- **API Models**: Only for complex reasoning or when local models struggle
- **Cost Strategy**: Minimize API usage while maintaining quality

---

## 🗂️ **CONFIGURATION REFERENCE**

### **API Keys & Credentials**
```bash
# Current Environment Variables (set in shell before docker-compose)
OPENROUTER_API_KEY=your_openrouter_api_key_here        # Primary API provider
GOOGLE_API_KEY=your_google_api_key_here               # Multimodal operations  
HUGGINGFACE_API_TOKEN=your_huggingface_token_here          # HF model access
```

### **Service Endpoints**
```bash
# Running Services
Mem0 Memory API:     http://localhost:8000
LangGraph Orchestrator: http://localhost:8080  
Ollama Local:        http://localhost:11434
LangFlow GUI:        [your-langflow-port]

# Planned Services  
GPTme Tool Execution: http://localhost:8090 (next to implement)
```

### **Local Model Configuration**
```bash
# Ollama Models Location
Host Path: C:\Users\nomad\.ollama\models\manifests\registry.ollama.ai\library

# Current Models & Assignments
mxbai-embed-large:    Mem0 embeddings (ACTIVE)
nomic-embed-text:     Backup embeddings
deepseek-r1:         Advanced local reasoning
qwen2.5-coder:       Code generation (GPTme target)
mistral:             General reasoning backup
```

### **Docker Configuration**
```bash
# Container Names & Ports
rag_mem0:        Port 8000 (Memory API)
rag_langgraph:   Port 8080 (Orchestration)  
rag_gptme:       Port 8090 (Tools - planned)

# Networks & Volumes
Network: gptme_rag_network
Volumes: gptme_mem0_data, gptme_langgraph_state, gptme_shared_logs
```

---

## 📁 **FILE LOCATIONS**

### **Core Project Structure**
```
~/rag-framework/
├── GPTme/
│   ├── docker-compose.yml           # ✅ Main orchestration (updated)
│   └── [GPTme service files]
├── mem0/
│   ├── Dockerfile                   # ✅ Updated with ollama client
│   ├── config.py                    # ✅ Local embeddings config
│   ├── mem0_server.py              # Memory API service
│   └── data/                       # Persistent ChromaDB storage
├── langgraph/
│   ├── orchestrator.py             # Multi-agent orchestration
│   ├── config.py                   # Agent configuration
│   └── workflows/                  # Workflow definitions
└── docs/                           # This reference guide
```

### **Configuration Files**
```bash
# Memory Configuration (Current - Working)
File: ~/rag-framework/mem0/config.py
Purpose: Ollama local embeddings + OpenRouter LLM config
Status: ✅ Functional with mxbai-embed-large

# Docker Orchestration (Current - Working) 
File: ~/rag-framework/GPTme/docker-compose.yml
Purpose: Multi-service container coordination
Updates: Lines 29, 53, 56 - Ollama host integration
Status: ✅ Functional with host.docker.internal:11434

# LangGraph Configuration (Current - Orchestration Only)
File: ~/rag-framework/langgraph/orchestrator.py  
Purpose: Multi-agent workflow coordination
Status: ✅ Memory integration working, ❌ Tool execution simulated
```

---

## 🔧 **CURRENT INTEGRATION STATUS**

### **Mem0 Memory Layer** ✅
```yaml
Configuration:
  Embeddings: ollama:mxbai-embed-large (local)
  LLM: openrouter:g
# RAG System Reference Guide

This guide documents how to run, validate, and demo the current RAG stack on your machine. It also includes an easy, reader‑friendly manual you can share internally for hands‑on testing and feedback.

## Stack Overview
- Services: LangGraph (orchestrator), Mem0 (memory), GPTme (tool execution API)
- Ports:
  - LangGraph API: http://localhost:8080
  - Mem0 API: http://localhost:8000
  - GPTme API: http://localhost:8090
- Persistence:
  - Mem0 uses a Chroma DB volume `gptme_mem0_data` mounted at `/app/data`
  - LangGraph uses `gptme_langgraph_state` for workflow state at `/app/state`
- Models:
  - LLMs: OpenRouter via `OPENROUTER_API_KEY`
  - Embeddings: Local Ollama at `http://host.docker.internal:11434` (no external cost)

## Prerequisites
- Docker Desktop (with Linux containers)
- PowerShell (Windows)
- OpenRouter API key exported in shell before starting:
  - `$Env:OPENROUTER_API_KEY = "<your-openrouter-key>"`
- Ollama running locally at `http://localhost:11434` (for embeddings used by Mem0)

## Start/Stop
- Start (from repo root):
  - `$Env:OPENROUTER_API_KEY = "<your-openrouter-key>"`
  - `docker compose -f GPTme/docker-compose.yml up -d mem0 langgraph gptme`
- Stop:
  - `docker compose -f GPTme/docker-compose.yml down`

## Health Checks
- Run the provided script:
  - `./scripts/health_check.ps1`
- Manual checks:
  - `Invoke-RestMethod http://localhost:8000/health`
  - `Invoke-RestMethod http://localhost:8080/health`
  - `Invoke-RestMethod http://localhost:8090/health`

## Demo Scenarios (Quick)
- Orchestration + Tool Execution (creates a file via GPTme):
  - `./scripts/demo_orchestrate.ps1`
  - Expected: LangGraph returns status completed; `GPTme/workspace` shows new file (e.g., `demo.txt ...`).
- Memory Add + Read (Mem0):
  - `./scripts/demo_memory.ps1`
  - Expected: POST /add returns success; GET /memories includes the stored memory.

## Phase 2 & 3 Verification (Updated)
- Test 1: Basic LangGraph orchestration
  - `Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8080/orchestrate' -Body (@{ task='test basic functionality'; user_id='test_user' } | ConvertTo-Json)`
- Test 2: Memory integration
  - `Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8080/orchestrate' -Body (@{ task='remember that user prefers detailed technical analysis'; user_id='verification_test' } | ConvertTo-Json)`
- Test 3: Verify memory is stored
  - `Invoke-RestMethod 'http://localhost:8000/memories?user_id=verification_test'`
- Test 4: Tool execution reality (file creation)
  - `Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8080/orchestrate' -Body (@{ task='create a file called test.txt with current timestamp and system info'; user_id='tool_test' } | ConvertTo-Json)`
  - Expected: File appears under `GPTme/workspace/` with timestamp + system info

### Persistence Validation
- Restart LangGraph:
  - `docker restart rag_langgraph; Start-Sleep 5; Invoke-RestMethod http://localhost:8080/health`
- Check memory still present after restarts:
  - `Invoke-RestMethod 'http://localhost:8000/memories?user_id=verification_test'`
- Volumes present:
  - `docker volume ls | findstr gptme`
  - Inspect mounts:
    - `docker inspect rag_mem0 --format '{{json .Mounts }}'`
    - `docker inspect rag_langgraph --format '{{json .Mounts }}'`
- Inspect container data:
  - `docker exec rag_mem0 sh -lc 'ls -la /app/data/'`
  - `docker exec rag_langgraph sh -lc 'ls -la /app/state/'`

## Troubleshooting
- PowerShell `curl` alias:
  - Use `curl.exe` or PowerShell cmdlets (`iwr`/`irm`) and include `http://` scheme
- Mem0 embedding failures:
  - Ensure Ollama is running at `http://localhost:11434`
  - Compose sets `OLLAMA_HOST=http://host.docker.internal:11434` for cross-container access
- Keys and access errors:
  - Set `$Env:OPENROUTER_API_KEY` before starting services
- Logs:
  - `docker logs --since 5m rag_langgraph`
  - `docker logs --since 5m rag_mem0`
  - `docker logs --since 5m rag_gptme`

## Current Capabilities (Now)
- Orchestrate tasks via LangGraph (`/orchestrate`)
- Real memory operations through Mem0 (`/add`, `/search`, `/memories`) with persistent storage
- Real tool execution via GPTme HTTP API (`/execute`) — file creation demo wired into LangGraph

## Roadmap (Near‑Term Ideas)
- Expand GPTme actions: safe shell, file read/list, web fetch
- Add a simple web UI for demos (no-code tester surface)
- Multi-user memory scoping and org/project separation in Mem0
- Tool result visualization and audit logs in a shared dashboard

---

# User Manual (Non‑Technical Demo)

This is a simple, step‑by‑step demo for colleagues to try the current system and share feedback.

## What This Demo Does
- Runs an AI “orchestrator” that:
  - Plans a task
  - Retrieves relevant memory
  - Executes a tool (creates a file)
  - Saves what it learned to memory

## One‑Time Setup
1) Ensure Docker Desktop is running
2) Get an OpenRouter API key (ask team lead)
3) Open PowerShell and run:
   - `cd C:\Users\nomad\OneDrive\Desktop\LANGFLOW`
   - `$Env:OPENROUTER_API_KEY = "<your-openrouter-key>"`
   - `docker compose -f GPTme/docker-compose.yml up -d mem0 langgraph gptme`
4) Verify everything is healthy:
   - `./scripts/health_check.ps1`

## Run the Demo
1) Create a file via the AI orchestrator:
   - `./scripts/demo_orchestrate.ps1`
   - Look for a new file in `GPTme/workspace` (named like `demo.txt ...`)
2) Save and retrieve a memory:
   - `./scripts/demo_memory.ps1`

## What To Expect
- The demo prints a JSON response showing the steps (planning, memory_search, execution, memory_update)
- You’ll see a new file created under `GPTme/workspace`
- You’ll see memory saved and then retrieved

## Share Feedback
- What worked or surprised you?
- What else would you want the tool to do? (e.g., summarize docs, run checks, fetch pages)
- Any errors or confusing steps?
- Please capture a screenshot of the terminal output and send it to the team channel.

## Quick Tips
- If a “curl” command fails, use `Invoke-RestMethod` (PowerShell) and ensure the URL starts with `http://`
- If health checks fail, restart services: `docker compose -f GPTme/docker-compose.yml up -d`
