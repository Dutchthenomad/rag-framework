# Project Status + Demo Invite (RAG Pilot)

Welcome! This short guide invites everyone to try our AI pilot, see what’s working today, and share feedback that will shape what we build next.

## What’s Ready Today
- Orchestration: An AI “conductor” plans tasks and coordinates steps
- Memory: Facts can be stored/retrieved and persist across restarts
- Tools: The AI can perform real actions (creates files in a shared workspace)

Why we’re excited: This is the foundation for knowledge workflows that remember preferences, act on decisions, and leave auditable traces.

## Fast Path: One‑Click Walkthrough
No terminal knowledge needed. This runs checks, a simple tool demo, and a memory demo.

1) Open File Explorer and navigate to `C:\Users\nomad\OneDrive\Desktop\LANGFLOW\scripts`
2) Right‑click `demo_walkthrough.ps1` → Run with PowerShell
3) Follow the on‑screen prompts; you’ll see:
   - Service health (all green)
   - A file created in `GPTme/workspace`
   - A memory saved and then retrieved

If Windows blocks scripts, open PowerShell and run:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
then run the script again.

## Manual Path (If You Prefer Commands)
1) One‑time setup (5–7 minutes):
   - Requirements: Docker Desktop, PowerShell, OpenRouter API key
   - In PowerShell:
     - `cd C:\Users\nomad\OneDrive\Desktop\LANGFLOW`
     - `$Env:OPENROUTER_API_KEY = "<your-openrouter-key>"`
     - `docker compose -f GPTme/docker-compose.yml up -d mem0 langgraph gptme`
   - Check health: `./scripts/health_check.ps1`
2) Create a file via AI:
   - `./scripts/demo_orchestrate.ps1`
   - Inspect: `GPTme/workspace` (you’ll see a new file)
3) Save and retrieve a memory:
   - `./scripts/demo_memory.ps1`

## What To Expect
- A step-by-step result: planning → memory_search → execution → memory_update
- A new file in `GPTme/workspace` with a timestamp and system info
- A memory entry returned back to you

## Where We’re Going Next
- More powerful tools: safe shell, file read/list, web fetch, code checks
- Knowledge base integration: structured sources and policy-aware access
- Simple demo UI: click-to-run tasks with visible results and history
- Team spaces: share, search, and reuse prior results across teams

## FAQ
- What leaves my machine?
  - LLM calls use your OpenRouter key; embeddings run locally via Ollama.
- Can I change the task?
  - Yes: `./scripts/demo_orchestrate.ps1 -Task "create a file called report.txt"`
- Can I test with my name?
  - Yes: add `-UserId your_name` to the scripts.

## Troubleshooting
- “curl” errors: prefer `Invoke-RestMethod`/`Invoke-WebRequest`, or use `curl.exe` with `http://`
- Health failing: `docker compose -f GPTme/docker-compose.yml up -d` and rerun `./scripts/health_check.ps1`
- No file appears: rerun the orchestration script and refresh `GPTme/workspace`

## Share Feedback (Please!)
- What felt useful or surprising?
- What would you want it to do next?
- Any errors or confusing steps?
- Please share screenshots of your terminal results in the team channel.

For engineering details and deeper runbooks, see `rag_system_reference_guide.md`.
