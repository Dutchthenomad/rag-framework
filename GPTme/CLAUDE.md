# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a containerized GPTme installation configured for RAG framework development. GPTme is an LLM CLI tool that provides code execution, file manipulation, and interactive development capabilities through OpenRouter API integration.

## Architecture

### Container Structure
- **Base**: Python 3.11-slim container with GPTme v0.28.0 installed via pipx
- **Service Name**: `rag_gptme` (part of `rag_network` for future multi-service integration)
- **Working Directory**: `/workspace` (mounted to `./workspace/`)
- **Configuration**: `/root/.config/gptme/` (mounted to `./config/`)
- **Logs**: `/root/.local/share/gptme/logs/` (mounted to `./logs/`)

### Key Configuration Files
- `config.toml`: GPTme configuration with security-focused tool allowlist and OpenRouter model settings
- `.env`: Contains `OPENROUTER_API_KEY` for API authentication
- `docker-compose.yml`: Service orchestration with persistent volumes and network configuration

### OpenRouter Integration
GPTme is configured to use OpenRouter as the LLM provider, requiring:
- Environment variable: `OPENROUTER_API_KEY` (not `OPENAI_API_KEY`)
- Provider auto-detection handles base URL configuration
- Default model: `openrouter/meta-llama/llama-3.1-405b-instruct`

## Common Commands

### Container Operations
```bash
# Build the GPTme container
docker-compose build

# Run GPTme interactively
docker-compose run --rm gptme

# Run GPTme with a specific prompt
docker-compose run --rm gptme gptme "Your prompt here"

# Run with specific model
docker-compose run --rm gptme gptme -m "openai/gpt-3.5-turbo" "Your prompt"

# Access container shell for debugging
docker-compose run --rm gptme bash
```

### Environment Management
```bash
# Check OpenRouter API key is set
docker-compose run --rm gptme bash -c "env | grep OPENROUTER"

# Verify GPTme version and configuration
docker-compose run --rm gptme gptme --version

# View container configuration
docker-compose run --rm gptme bash -c "cat /root/.config/gptme/config.toml"
```

### File Operations
All file operations occur in the mounted `./workspace/` directory and persist between container runs. GPTme logs are stored in `./logs/` with individual conversation directories.

## Security Configuration

### Tool Restrictions
The `TOOL_ALLOWLIST` in `config.toml` restricts GPTme to essential tools:
- `save,append,patch,ipython,shell,browser`

### API Key Management
- OpenRouter API key stored in `.env` file (excluded from git)
- Environment variable `OPENROUTER_API_KEY` passed to container
- **Critical**: Use `OPENROUTER_API_KEY`, not `OPENAI_API_KEY` for OpenRouter integration

## Network Architecture

The container runs on `rag_network` (Docker bridge), designed for integration with RAG framework components (Mem0, LangGraph). This isolated network enables secure inter-service communication while maintaining container isolation.

## Current RAG Framework Status

### Deployed Services
- **Mem0 (Port 8000)**: OPERATIONAL - Memory service with ChromaDB storage
- **LangGraph (Port 8080)**: RUNNING - Multi-agent orchestration service
- **GPTme**: CONFIGURED - Container built but not running as API service

### Critical Issues Identified
- **Tool Execution**: LangGraph uses SIMULATED execution only, no real GPTme integration
- **Memory Integration**: BROKEN - LangGraph claims success but no data reaches Mem0
- **GPTme API**: MISSING - No REST API interface for tool execution
- **End-to-End Flow**: INCOMPLETE - Infrastructure deployed but core functionality broken

### Next Session Priorities
1. Implement actual GPTme API interface for real tool execution
2. Fix Mem0 integration in LangGraph (data not persisting)
3. Connect real tools instead of simulation placeholders
4. Test actual end-to-end workflow with real data flow

### Architecture Reality Check
Current state: Infrastructure containers running, APIs responding, but underlying integration non-functional. Focus needed on implementation vs deployment.

## Troubleshooting

### OpenRouter Authentication Issues
- Ensure `.env` contains valid `OPENROUTER_API_KEY`
- Verify environment variable is passed correctly in `docker-compose.yml`
- Check OpenRouter account has sufficient credits

### Container Configuration Issues
- Rebuild container after config changes: `docker-compose build`
- Verify volume mounts are accessible: `ls -la workspace/ config/ logs/`
- Check GPTme logs in `./logs/` directories for error details

### File Operations
- Files created by GPTme are owned by root due to container user
- Persistent files are stored in `./workspace/` directory
- Configuration changes require container rebuild to take effect