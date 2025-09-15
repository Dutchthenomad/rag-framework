RAG Framework 🚀






Production-ready containerized Retrieval-Augmented Generation (RAG) framework combining:

LangGraph → multi-agent orchestration

Mem0 → persistent memory

GPTme → tool execution

for fully autonomous AI workflows.

🏗️ Architecture
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│   GPTme     │    │  LangGraph   │    │    Mem0     │
│   :8090     │◄──►│   :8080      │◄──►│   :8000     │
│ Tool Exec   │    │ Orchestration│    │ Vector Mem  │
└─────────────┘    └──────────────┘    └─────────────┘

Core Components

🔧 GPTme — tool execution engine (shell, file ops, code execution)

🤖 LangGraph — multi-agent orchestration with state & decision routing

🧠 Mem0 — persistent memory via vector store & contextual retrieval

🐳 Docker — containerized deployment with service mesh networking

📌 Current Status
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   LangGraph     │    │      Mem0        │    │     GPTme       │
│  Orchestrator   │◄──►│   Memory Layer   │◄──►│  Tool Executor  │
└─────────────────┘    └──────────────────┘    └─────────────────┘

Responsibilities

LangGraph (Orchestration Layer)

Coordinates workflows, handles decision-making

Project analysis & commit scope detection

Quality gates and approval workflows

Error recovery (conflicts, failures)

Mem0 (Memory Layer)

Maintains history & project knowledge

Learns successful commit strategies

Tracks decisions for continuous improvement

Preserves context across sessions

GPTme (Execution Layer)

File analysis and categorization

Git operations (commit, push, branch)

Documentation generation (README, changelogs, etc.)

Safety verification before execution

🚀 Quick Start
Prerequisites

Docker & Docker Compose (v3.8+)

Git

OpenRouter API Key (get one here
)

Setup & Launch
# Clone
git clone https://github.com/Dutchthenomad/rag-framework.git
cd rag-framework

# Configure
cp .env.template .env
# Edit .env and add OPENROUTER_API_KEY

# Start services
docker-compose up -d
docker-compose ps

Health Checks
curl http://localhost:8000/health  # Mem0
curl http://localhost:8080/health  # LangGraph
curl http://localhost:8090/health  # GPTme

📊 Service Endpoints
Service	Port	Health Check	API Docs
Mem0	8000	/health	mem0-api.md

LangGraph	8080	/health	langgraph-api.md

GPTme	8090	/health	gptme-api.md
🛠️ Development
# Dev environment with hot reload
docker-compose -f docker-compose.dev.yml up

# Tests
./scripts/testing/run-tests.sh
./scripts/testing/health-check.sh

Project Structure
rag-framework/
├── services/       # Containerized services
│   ├── gptme/      # Tool execution
│   ├── langgraph/  # Orchestrator  
│   ├── mem0/       # Memory layer
│   └── shared/     # Common configs
├── tests/          # Unit & integration tests
├── docs/           # Architecture & API docs
├── scripts/        # Utilities
└── .github/        # CI/CD workflows

🧪 Testing
pytest tests/unit/          # Unit
pytest tests/integration/   # Integration
pytest tests/integration/test_end_to_end.py  # E2E
pytest --cov=services tests/ # Coverage

📚 Documentation

Architecture Overview

Development Setup

API Reference

Deployment Guide

Troubleshooting

🔧 Configuration
Environment Variables
Variable	Description	Required	Default
OPENROUTER_API_KEY	API key for LLM access	✅	-
GPTME_WORKSPACE	GPTme workspace directory	❌	/workspace
TOOL_ALLOWLIST	Allowed GPTme tools	❌	save,append,patch,ipython,shell,browser
DEBUG	Debug logging	❌	false

See configs:

GPTme

LangGraph

Mem0

🤝 Contributing

We welcome PRs! Please see CONTRIBUTING.md
.

📊 Monitoring & Observability

Health endpoints (/health)

Structured logging

Metrics collection

Request tracing

🔒 Security

API key via environment variables

GPTme tool allowlists

Network isolation in Docker

Automated dependency scanning

📈 Performance

Multi-stage Docker builds

Optimized service mesh

Persistent storage

Automated health monitoring

📄 License

MIT License – see LICENSE
.

🙋 Support

📖 Docs

🐛 GitHub Issues

💬 Discussions

**Built with ❤️ by the RAG Framework Team**

[![GitHub stars](https://img.shields.io/github/stars/Dutchthenomad/rag-framework?style=social)](https://github.com/Dutchthenomad/rag-framework/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Dutchthenomad/rag-framework?style=social)](https://github.com/Dutchthenomad/rag-framework/network/members)
