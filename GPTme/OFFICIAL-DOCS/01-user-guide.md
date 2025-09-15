# GPTme User Guide

## Overview

**gptme** is a personal AI assistant and agent platform that runs in your terminal and browser, equipped with powerful tools to execute code, edit files, browse the web, and more - acting as an intelligent copilot for your computer.

### Core Components

- **gptme CLI**: The main command-line interface for terminal-based interactions
- **gptme-server**: A server component for running gptme as a service  
- **gptme-webui**: A web interface for browser-based interactions
- **gptme-agent-template**: A template for creating custom AI agents

The system can execute python and bash, edit local files, search and browse the web, and much more through its rich set of built-in tools and extensible tool system.

## Getting Started

### Installation

To install gptme, we recommend using `pipx`:

```bash
pipx install gptme
```

If pipx is not installed, you can install it using pip:

```bash
pip install --user pipx
```

> **Note**: Windows is not directly supported, but you can run gptme using WSL or Docker.

### First Usage

To start your first chat, simply run:

```bash
gptme
```

This will start an interactive chat session with the AI assistant.

If you haven't set a LLM provider API key in the environment or configuration, you will be prompted for one which will be saved in the configuration file.

### Quick Examples

Here are some compelling examples to get you started:

```bash
# Create applications and games
gptme 'write a web app to particles.html which shows off an impressive and colorful particle effect using three.js'
gptme 'create a performant n-body simulation in rust'

# Work with files and code
gptme 'summarize this' README.md
gptme 'refactor this' main.py
gptme 'what do you see?' image.png  # vision

# Development workflows
git status -vv | gptme 'commit'
make test | gptme 'fix the failing tests'
gptme 'implement this' https://github.com/gptme/gptme/issues/286

# Chain multiple tasks
gptme 'make a change' - 'test it' - 'commit it'

# Resume conversations
gptme -r
```

## Usage Patterns

### Commands

You can use these slash-commands for various actions within the chat:

- `/undo` - Undo the last action
- `/log` - Show the conversation log
- `/tools` - Show available tools
- `/edit` - Edit the conversation in your editor
- `/rename` - Rename the conversation
- `/fork` - Create a copy of the conversation
- `/summarize` - Summarize the conversation
- `/replay` - Re-execute codeblocks in the conversation
- `/help` - Show help message
- `/exit` - Exit the program

### Interfaces

Besides the CLI, gptme can be used through:

- **gptme-webui**: Modern Web Interface - A web-based interface
- **Desktop app** (WIP) - Desktop application
- **GitHub Bot** - GitHub bot integration

## Key Features

### Writing Files

You can ask the assistant to create new files or modify existing ones. The assistant will use the `save` tool to create files with the specified content.

### Making Changes

You can start chats and request changes directly from the command line. The contents of any mentioned text files will be included as context, and the assistant will generate patches to apply the requested changes using the `patch` tool.

Example:
```bash
gptme 'make improvements to life.py so dead cells fade out over time'
```

### Browser Integration

With the Browser tool installed, the assistant can read URLs and "see" web pages by taking screenshots and viewing them.

### Multiprompt Syntax

The `-` separator allows you to chain multiple prompts together, letting the assistant finish running tools for one prompt before moving on to the next:

```bash
gptme 'create a project' - 'add tests' - 'commit changes'
```

This is particularly useful for breaking down complex tasks into steps and creating automation workflows.

### Skip Confirmation Prompts

You can skip confirmation prompts using the `--no-confirm` flag:

```bash
gptme --no-confirm 'create a snake game using curses in snake.py, dont run it'
```

### Non-interactive Mode

The `--non-interactive` flag runs gptme in a mode that terminates after completing all prompts:

```bash
gptme --non-interactive 'create a snake game using curses in snake.py, dont run it' '-' 'make the snake green and the apple red'
```

> **Note**: `--non-interactive` implies `--no-confirm`, so you don't need to specify both.

### Pre-commit Integration

gptme integrates with pre-commit to catch code quality issues early. When enabled, it will automatically run pre-commit checks after file modifications to let the assistant address issues without human intervention.

- Enabled automatically if a `.pre-commit-config.yaml` exists in any parent directory
- Can be explicitly enabled/disabled with `GPTME_CHECK=true/false`
- Runs after file modifications to catch issues early
- Shows output in conversation when issues are found

## Next Steps

- Learn about available [Tools](https://gptme.org/docs/tools.html)
- Explore different [Providers](https://gptme.org/docs/providers.html)
- Set up the [Server](https://gptme.org/docs/server.html) for web access
- Try the [Examples](https://gptme.org/docs/examples.html)

## Support

For any issues, please visit the [issue tracker](https://github.com/gptme/gptme/issues).

---

*For detailed information about tools and configuration, see the other documentation files in this archive.*
