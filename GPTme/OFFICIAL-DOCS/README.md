# GPTme Official Documentation Archive

This directory contains a comprehensive, well-organized archive of the official GPTme documentation, focused on the essential user guide content. The documentation has been structured for easy navigation and reference.

## 📚 Documentation Contents

### Core Documentation Files

1. **[01-user-guide.md](01-user-guide.md)** - Complete user guide covering:
   - Overview and core components
   - Installation and setup
   - Getting started with examples
   - Usage patterns and commands
   - Key features and workflows
   - Advanced usage modes

2. **[02-tools-reference.md](02-tools-reference.md)** - Comprehensive tools reference:
   - File system tools (Read, Save, Append, Patch)
   - Code & development tools (Python, Shell, Tmux)
   - Web & research tools (Browser, RAG, Chats)
   - Visual & interactive tools (Vision, Screenshot, Computer)
   - Advanced workflow tools (Subagent, TTS, MCP)
   - Tool combinations and best practices

3. **[03-configuration-guide.md](03-configuration-guide.md)** - Complete configuration guide:
   - Configuration hierarchy and files
   - Global, project, and chat configurations
   - Environment variables and feature flags
   - Provider setup and API keys
   - Advanced configuration options
   - Troubleshooting and best practices

4. **[SITE-STRUCTURE-REFERENCE.md](SITE-STRUCTURE-REFERENCE.md)** - Original site structure mapping

## 🎯 What's Included

This archive focuses on the **essential user-facing documentation** that covers:

- ✅ **Getting Started** - Installation, first usage, quick examples
- ✅ **Core Usage** - Commands, interfaces, key features
- ✅ **Tools Reference** - Complete overview of all available tools
- ✅ **Configuration** - All configuration options and setup
- ✅ **Best Practices** - Security, performance, workflow recommendations

## 🔗 What's Summarized with Links

For comprehensive coverage without overwhelming detail, verbose sections are summarized with links to the full documentation:

- **API Reference** - [Full API docs](https://gptme.org/docs/api.html)
- **Developer Guide** - [Contributing](https://gptme.org/docs/contributing.html), [Building](https://gptme.org/docs/building.html)
- **Advanced Topics** - [Agents](https://gptme.org/docs/agents.html), [Server](https://gptme.org/docs/server.html), [MCP](https://gptme.org/docs/mcp.html)
- **Examples & Demos** - [Examples](https://gptme.org/docs/examples.html), [Demos](https://gptme.org/docs/demos.html)
- **Release Information** - [Changelog](https://gptme.org/docs/changelog.html), [Timeline](https://gptme.org/docs/timeline.html)

## 🚀 Quick Start

### New to GPTme?
Start with **[01-user-guide.md](01-user-guide.md)** for:
- Installation instructions
- First usage steps
- Quick examples to get you started

### Need Tool Information?
Check **[02-tools-reference.md](02-tools-reference.md)** for:
- Complete tool catalog
- Usage examples
- Tool combinations
- Security considerations

### Setting Up Configuration?
See **[03-configuration-guide.md](03-configuration-guide.md)** for:
- Configuration file locations
- API key setup
- Environment variables
- Advanced features

## 📖 About GPTme

**GPTme** is a personal AI assistant and agent platform that runs in your terminal and browser, equipped with powerful tools to execute code, edit files, browse the web, and more - acting as an intelligent copilot for your computer.

### Key Features
- 🖥️ **Terminal & Web Interfaces** - CLI, web UI, and desktop app
- 🛠️ **Rich Tool Ecosystem** - File operations, code execution, web browsing, vision
- 🔧 **Highly Configurable** - Multiple configuration levels and customization options
- 🌐 **Multi-Provider Support** - OpenAI, Anthropic, local models, and more
- 🤖 **Agent Capabilities** - Subagents, automation workflows, and complex task handling

### Core Components
- **gptme CLI** - Main command-line interface
- **gptme-server** - Server component for web access
- **gptme-webui** - Modern web interface
- **gptme-agent-template** - Custom agent creation

## 🔗 Official Resources

- **Official Website**: https://gptme.org/
- **Full Documentation**: https://gptme.org/docs/
- **GitHub Repository**: https://github.com/gptme/gptme
- **Issue Tracker**: https://github.com/gptme/gptme/issues
- **Discord Community**: https://discord.gg/NMaCmmkxWv
- **Twitter/X**: https://x.com/gptmeorg

## 📅 Archive Information

- **Source**: https://gptme.org/docs/
- **Archive Date**: January 9, 2025
- **Archive Method**: Firecrawl MCP tool
- **Focus**: User guide and essential documentation
- **Organization**: Logical grouping with cross-references

## 🔄 Keeping Updated

This archive represents a snapshot of the GPTme documentation. For the latest information:

1. **Check the official docs**: https://gptme.org/docs/
2. **Review recent releases**: https://gptme.org/docs/changelog.html
3. **Follow project updates**: https://github.com/gptme/gptme

## 💡 Usage Tips

1. **Start with the User Guide** - Get familiar with basic concepts and installation
2. **Explore Tools Gradually** - Begin with file and code tools, then expand to advanced features
3. **Configure for Your Workflow** - Set up API keys, customize prompts, and configure tools
4. **Join the Community** - Get help and share experiences on Discord
5. **Contribute Back** - Report issues, suggest improvements, or contribute code

---

*This documentation archive provides a comprehensive foundation for using GPTme effectively. For the most current information and updates, always refer to the official documentation at https://gptme.org/docs/*

## HTTP API & Demo UI (Project Integration)

In this project, GPTme also runs as an HTTP service with a built-in browser demo.

- Container name: `rag_gptme`
- Endpoints (exposed at `http://localhost:8090`):
  - `GET /` – Browser demo (health, orchestrate, memory)
  - `GET /health` – Service health
  - `POST /execute` – Tool operations
    - Actions: `execute_task` (interprets tasks like “create a file called …”), `create_file` (explicit file write)
- Environment:
  - `GPTME_WORKSPACE=/workspace` – mounted volume for file ops
  - `LANGGRAPH_BASE_URL`, `MEM0_BASE_URL` – used by the UI proxy to reach LangGraph/Mem0

Example (PowerShell):

```
$body = @{ action = 'create_file'; parameters = @{ file_name = 'hello.txt'; content = 'hi there' } } | ConvertTo-Json
Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8090/execute' -Body $body
```
