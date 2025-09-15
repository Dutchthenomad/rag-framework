# GPTme Tools Reference

GPTme's tools enable AI agents to execute code, edit files, browse the web, process images, and interact with your computer. This document provides a comprehensive overview of all available tools.

## Tool Categories

### 📁 File System Tools

#### Read
Read the contents of files in any format.
- **Usage**: Use the `cat` command with the `shell` tool
- **Example**: `shell: cat file.txt`

#### Save
Create or overwrite files with given content.
- **Usage**: `save filename.py` followed by content
- **Features**: Automatically creates directories if needed
- **Example**: 
  ```
  save hello.py
  print("Hello world")
  ```

#### Append
Append content to existing files.
- **Usage**: `append filename.py` followed by content
- **Example**:
  ```
  append hello.py
  print("Additional content")
  ```

#### Patch
Apply precise changes to existing files using git conflict markers.
- **Usage**: Uses adapted git conflict marker syntax
- **Features**: 
  - Only one patch block per tool use
  - Keeps patches small and focused
  - Avoids placeholders that may cause failures
- **Example**:
  ```
  patch src/hello.py
  <<<<<<< ORIGINAL
      print("Hello world")
  =======
      name = input("What is your name? ")
      print(f"Hello {name}")
  >>>>>>> UPDATED
  ```

### 💻 Code & Development Tools

#### Python
Execute Python code interactively with full library access.
- **Features**:
  - Uses IPython for REPL-like experience
  - Persists session between calls
  - Returns result of last expression
  - Full access to Python libraries
- **Example**:
  ```python
  def fib(n):
      if n <= 1:
          return n
      return fib(n - 1) + fib(n - 2)
  fib(10)
  ```

#### Shell
Execute shell commands with bash.
- **Features**:
  - Stateful bash shell
  - Configurable timeout via `GPTME_SHELL_TIMEOUT`
  - Access to system programs (apt-get, docker, git, pandoc, etc.)
- **Example**:
  ```bash
  ls -la
  git status
  npm install
  ```

#### Tmux
Manage long-running processes in terminal sessions.
- **Requirements**: tmux must be installed
- **Use Cases**: Interactive applications, dev servers, training scripts
- **Commands**:
  - `new_session <command>`: Start new session
  - `send_keys <session_id> <keys>`: Send input to session
  - `inspect_pane <session_id>`: View session content
  - `kill_session <session_id>`: Terminate session
  - `list_sessions`: Show active sessions

### 🌐 Web & Research Tools

#### Browser
Browse websites, take screenshots, and read web content.
- **Backends**:
  - **Playwright**: Full automation with screenshots
  - **Lynx**: Text-only browser for basic reading
- **Features**:
  - Read web pages: `read_url('https://example.com')`
  - Search engines: `search('query', 'google'|'duckduckgo'|'perplexity')`
  - Screenshots: `screenshot_url('https://example.com')`
  - Console logs: `read_logs()`
- **Installation**:
  ```bash
  # Playwright backend
  pipx install 'gptme[browser]'
  PW_VERSION=$(pipx runpip gptme show playwright | grep Version | cut -d' ' -f2)
  pipx run playwright==$PW_VERSION install chromium-headless-shell
  
  # Lynx backend
  sudo apt install lynx  # Ubuntu
  brew install lynx      # macOS
  ```

#### RAG (Retrieval-Augmented Generation)
Index and semantically search through text files.
- **Installation**: `pipx install gptme-rag`
- **Features**:
  - `rag_index()`: Index current directory
  - `rag_search("query")`: Search indexed documents
  - `rag_status()`: Check index status
- **Configuration**: Configure in `gptme.toml`
  ```toml
  [rag]
  enabled = true
  post_process = false
  workspace_only = true
  ```

#### Chats
Search and analyze past conversation logs.
- **Features**:
  - `list_chats(max_results=5)`: List recent conversations
  - `search_chats('query')`: Search past conversations
  - `read_chat('id')`: Read specific conversation

### 👁️ Visual & Interactive Tools

#### Vision
Analyze images, diagrams, and visual content.
- **Requirements**: Vision-capable model (GPT-4o, Anthropic, Llama 3.2)
- **Features**: Automatically scales large images (>1MB)
- **Usage**: `view_image('path/to/image.jpg')`

#### Screenshot
Capture your screen for visual context.
- **Platforms**: macOS (screencapture), Linux (scrot/gnome-screenshot)
- **Usage**: `screenshot(path=None)`

#### Computer
Control desktop applications through visual interface.
- **⚠️ Warning**: Experimental feature with security implications
- **Platforms**: X11 (Linux), macOS
- **Requirements**:
  - Linux: `sudo apt install xdotool`
  - macOS: `brew install cliclick` + accessibility permissions
- **Actions**:
  - `computer("screenshot")`: Take screenshot
  - `computer("key", text="ctrl+c")`: Send key sequence
  - `computer("type", text="Hello")`: Type text
  - `computer("left_click")`: Mouse clicks
  - `computer("mouse_move", coordinate=(100, 200))`: Move mouse

### ⚡ Advanced Workflow Tools

#### Subagent
Delegate subtasks to specialized agent instances.
- **Features**:
  - `subagent("agent-id", "task description")`: Start subagent
  - `subagent_wait("agent-id")`: Wait for completion
  - `subagent_status("agent-id")`: Check status
- **Use Cases**: Breaking down complex tasks, parallel processing

#### TTS (Text-to-Speech)
Convert responses to speech for hands-free interaction.
- **Backend**: Uses Kokoro for local TTS generation
- **Installation**: `pipx install gptme[tts]`
- **Features**:
  - Speed control: `set_speed(0.5-2.0)`
  - Volume control: `set_volume(0.0-1.0)`
  - Non-blocking operation
  - Automatic text cleaning
- **Environment Variables**:
  - `GPTME_TTS_VOICE`: Set voice
  - `GPTME_VOICE_FINISH`: Wait for speech completion

#### MCP (Model Context Protocol)
Extend gptme with custom tools through external servers.
- **Purpose**: Integration with external tools and services
- **Configuration**: Configure in `gptme.toml` under `[mcp]` section
- **See**: [MCP Documentation](https://gptme.org/docs/mcp.html) for details

## Tool Combinations

The real power emerges when tools work together:

### Web Research + Code
- **Browser** + **Python**: Browse documentation and implement solutions
- **Example**: Research API documentation, then implement integration

### Visual Development
- **Vision** + **Patch**: Analyze UI mockups and update code accordingly
- **Example**: View design mockup, then patch CSS/HTML to match

### System Automation
- **Shell** + **Python**: Combine system commands with data processing
- **Example**: Run system diagnostics, then analyze results with Python

### Interactive Debugging
- **Screenshot** + **Computer**: Visual debugging and interface automation
- **Example**: Take screenshot, identify UI elements, automate interactions

### Knowledge-Driven Development
- **RAG** + **Chats**: Learn from documentation and past conversations
- **Example**: Search indexed docs and previous solutions for context

## Configuration

### Tool Selection
Configure which tools are available:
```bash
# Environment variables
TOOL_ALLOWLIST="save,append,patch,ipython,shell,browser"
TOOL_MODULES="gptme.tools,custom.tools"
```

### Tool Format
Choose tool invocation format:
```bash
TOOL_FORMAT="markdown"  # Options: markdown, xml, tool
```

### Timeouts
Configure command timeouts:
```bash
GPTME_SHELL_TIMEOUT=30  # 30-second timeout for shell commands
```

## Best Practices

1. **Start Simple**: Begin with basic tools like `save`, `shell`, and `python`
2. **Combine Tools**: Use multiple tools together for complex workflows
3. **Use Patches**: Prefer `patch` over `save` for small file changes
4. **Leverage Context**: Use `read` and `vision` to understand existing code/files
5. **Chain Operations**: Use multiprompt syntax (`-`) for sequential tasks
6. **Test Incrementally**: Use `shell` to test changes before committing

## Security Considerations

- **Computer Tool**: Has direct system access - use with caution
- **Shell Tool**: Can execute any system command - review before running
- **Browser Tool**: Can access any website - be mindful of sensitive data
- **File Tools**: Can modify any accessible file - backup important data

---

*For complete tool documentation with examples, visit: https://gptme.org/docs/tools.html*
