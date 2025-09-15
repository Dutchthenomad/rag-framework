#!/usr/bin/env python3
import os
import re
import json
import platform
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
import httpx
from pydantic import BaseModel

app = FastAPI(title="GPTme Tool Service", version="1.0.0")

WORKSPACE_DIR = Path(os.environ.get("GPTME_WORKSPACE", "/workspace")).resolve()
LANGGRAPH_BASE = os.environ.get("LANGGRAPH_BASE_URL", "http://rag_langgraph:8080")
MEM0_BASE = os.environ.get("MEM0_BASE_URL", "http://rag_mem0:8000")


class ExecuteRequest(BaseModel):
    action: Optional[str] = None
    parameters: Dict[str, Any] = {}
    task: Optional[str] = None


def _safe_join(base: Path, *parts: str) -> Path:
    candidate = (base / Path(*parts)).resolve()
    if not str(candidate).startswith(str(base)):
        raise ValueError("Unsafe path traversal detected")
    return candidate


@app.get("/health")
def health():
    return {"status": "healthy", "service": "gptme", "version": "1.0.0"}


@app.get("/", response_class=HTMLResponse)
def ui_index():
    return """
    <!doctype html>
    <html lang='en'>
    <head>
      <meta charset='utf-8' />
      <meta name='viewport' content='width=device-width, initial-scale=1' />
      <title>RAG Pilot – Demo</title>
      <style>
        body { font-family: Segoe UI, Arial, sans-serif; margin: 24px; background:#f9fafb; }
        h1 { margin-bottom: 8px; }
        .card { background:#fff; border:1px solid #e5e7eb; border-radius:8px; padding:16px; margin:12px 0; }
        label { display:block; font-weight:600; margin:8px 0 4px; }
        input, textarea { width:100%; padding:8px; border:1px solid #d1d5db; border-radius:6px; }
        button { margin-top:8px; padding:8px 12px; border:0; border-radius:6px; background:#2563eb; color:#fff; cursor:pointer; }
        button:disabled { opacity:0.6; cursor:not-allowed; }
        pre { background:#0b1021; color:#e5e7eb; padding:12px; border-radius:8px; overflow:auto; }
        .row { display:flex; gap:12px; }
        .row > div { flex:1; }
      </style>
    </head>
    <body>
      <h1>RAG Pilot – Browser Demo</h1>
      <p>Try a task, create a file, and store/retrieve memory. Results appear below.</p>

      <div class="card">
        <h3>Health</h3>
        <button onclick="checkHealth()">Check All Services</button>
        <pre id="health"></pre>
      </div>

      <div class="card">
        <h3>Orchestrate a Task</h3>
        <label>Task</label>
        <input id="task" value="create a file called demo.txt with current timestamp and system info" />
        <label>User ID</label>
        <input id="userId" value="demo" />
        <button onclick="runOrchestrate()" id="runBtn">Run</button>
        <pre id="orchestrate"></pre>
      </div>

      <div class="card">
        <h3>Memory</h3>
        <div class="row">
          <div>
            <label>Message to Store</label>
            <input id="memMsg" value="remember that user prefers detailed technical analysis" />
            <label>User ID</label>
            <input id="memUser" value="verification_test" />
            <button onclick="addMemory()">Add Memory</button>
          </div>
          <div>
            <label>Lookup User ID</label>
            <input id="memLookup" value="verification_test" />
            <button onclick="getMemories()">Get Memories</button>
          </div>
        </div>
        <pre id="memory"></pre>
      </div>

      <script>
      async function checkHealth(){
        const res = await fetch('/ui/health');
        const j = await res.json();
        document.getElementById('health').textContent = JSON.stringify(j, null, 2);
      }
      async function runOrchestrate(){
        const btn = document.getElementById('runBtn');
        btn.disabled = true;
        try {
          const body = { task: document.getElementById('task').value, user_id: document.getElementById('userId').value };
          const res = await fetch('/ui/orchestrate', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(body) });
          const j = await res.json();
          document.getElementById('orchestrate').textContent = JSON.stringify(j, null, 2);
        } catch (e) {
          document.getElementById('orchestrate').textContent = String(e);
        } finally { btn.disabled = false; }
      }
      async function addMemory(){
        const body = { message: document.getElementById('memMsg').value, user_id: document.getElementById('memUser').value };
        const res = await fetch('/ui/add_memory', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(body) });
        const j = await res.json();
        document.getElementById('memory').textContent = JSON.stringify(j, null, 2);
      }
      async function getMemories(){
        const user = document.getElementById('memLookup').value;
        const res = await fetch('/ui/get_memories?user_id=' + encodeURIComponent(user));
        const j = await res.json();
        document.getElementById('memory').textContent = JSON.stringify(j, null, 2);
      }
      </script>
    </body>
    </html>
    """


# Simple UI-friendly proxy endpoints (avoid CORS by calling from same origin)
@app.get("/ui/health")
async def ui_health():
    async with httpx.AsyncClient(timeout=5) as client:
        results = {}
        for name, url in {
            "mem0": f"{MEM0_BASE}/health",
            "langgraph": f"{LANGGRAPH_BASE}/health",
            "gptme": "http://0.0.0.0:8090/health",
        }.items():
            try:
                r = await client.get(url)
                results[name] = r.json()
            except Exception as e:
                results[name] = {"error": str(e)}
        return results


@app.post("/ui/orchestrate")
async def ui_orchestrate(payload: Dict[str, Any]):
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(f"{LANGGRAPH_BASE}/orchestrate", json=payload)
        return JSONResponse(content=r.json(), status_code=r.status_code)


@app.post("/ui/add_memory")
async def ui_add_memory(payload: Dict[str, Any]):
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(f"{MEM0_BASE}/add", json=payload)
        return JSONResponse(content=r.json(), status_code=r.status_code)


@app.get("/ui/get_memories")
async def ui_get_memories(user_id: Optional[str] = None, agent_id: Optional[str] = None):
    params = {}
    if user_id: params["user_id"] = user_id
    if agent_id: params["agent_id"] = agent_id
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.get(f"{MEM0_BASE}/memories", params=params)
        return JSONResponse(content=r.json(), status_code=r.status_code)
@app.post("/execute")
def execute(req: ExecuteRequest):
    try:
        action = (req.action or "").lower().strip()
        params = req.parameters or {}

        # Explicit create_file action
        if action == "create_file":
            name = params.get("file_name") or params.get("name")
            if not name or not re.match(r"^[\w\-. ]+$", name):
                raise HTTPException(status_code=400, detail="Invalid or missing file_name")
            content = params.get("content", "")
            append = bool(params.get("append", False))
            target = _safe_join(WORKSPACE_DIR, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            mode = "a" if append else "w"
            with open(target, mode, encoding="utf-8") as f:
                f.write(content)
                if not content.endswith("\n"):
                    f.write("\n")
            return {
                "status": "ok",
                "action": "create_file",
                "path": str(target),
                "bytes": len(content.encode("utf-8")),
            }

        # Generic execute_task that can parse simple file creation intents
        # Allow task in either top-level or parameters
        task_value = req.task or req.parameters.get("task") if isinstance(req.parameters, dict) else None
        if action in ("", "execute_task") and task_value:
            task = task_value
            # Try to parse: "create a file called NAME" or "create a file named NAME"
            m = re.search(r"create a file (?:called|named) ([\w\-. ]+)", task, re.IGNORECASE)
            if m:
                name = m.group(1).strip()
                # Compose content with timestamp and simple system info
                now = datetime.now().isoformat()
                sysinfo = {
                    "system": platform.system(),
                    "release": platform.release(),
                    "version": platform.version(),
                    "python": platform.python_version(),
                }
                content = (
                    f"Task: {task}\n"
                    f"Timestamp: {now}\n"
                    f"System: {json.dumps(sysinfo)}\n"
                )
                target = _safe_join(WORKSPACE_DIR, name)
                target.parent.mkdir(parents=True, exist_ok=True)
                with open(target, "w", encoding="utf-8") as f:
                    f.write(content)
                return {
                    "status": "ok",
                    "action": "execute_task",
                    "interpreted": "create_file",
                    "path": str(target),
                    "bytes": len(content.encode("utf-8")),
                }
            # Fallback when we cannot interpret the task
            return {
                "status": "noop",
                "message": "Task not recognized for execution",
            }

        # Unsupported action
        raise HTTPException(status_code=400, detail=f"Unsupported action: {action or 'none'}")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
