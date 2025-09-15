# LangChain + VS Code Starter

This repo is a minimal, batteries-included starter to learn LangChain in VS Code with Jupyter notebooks _and_ Python scripts.

## What's inside
- `notebooks/00_hello_chain.ipynb` – first prompt chain.
- `notebooks/01_memory.ipynb` – conversation with memory.
- `notebooks/02_rag.ipynb` – document Q&A (RAG) using Chroma.
- `src/main.py` – simple CLI runner for your chain.
- `.env.example` – where to put API keys.
- `requirements.txt` – Python deps pinned to reasonable versions.
- `.vscode/launch.json` – run/debug config for scripts.
- `.vscode/settings.json` – quality-of-life settings for Python/Jupyter.
- `.vscode/tasks.json` – common tasks (setup venv, run, test).

## Quickstart
```bash
# 1) Create & activate a venv (Windows PowerShell shown)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install deps
pip install -r requirements.txt

# 3) Create a local .env file (copy from example)
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux

# 4) Start VS Code here
code .

# 5) Select the .venv Python interpreter in VS Code (Ctrl+Shift+P → 'Python: Select Interpreter')

# 6) Open notebooks in /notebooks and run cells (Jupyter extension required).
```

### Running the script
```bash
python src/main.py "Summarize: LangChain helps orchestrate LLM apps."
```
