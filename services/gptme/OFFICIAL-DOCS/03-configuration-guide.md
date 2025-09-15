# GPTme Configuration Guide

GPTme provides flexible configuration options through multiple configuration files and environment variables. This guide covers all configuration aspects to help you customize gptme for your needs.

## Configuration Hierarchy

GPTme uses three levels of configuration:

1. **Global Configuration** (`~/.config/gptme/config.toml`) - User-wide settings
2. **Project Configuration** (`gptme.toml`) - Project-specific settings
3. **Chat Configuration** (`config.toml` in chat log directory) - Chat-specific settings

Environment variables take precedence over configuration files, and CLI options override both.

## Global Configuration

### Location
The global configuration file is located at `~/.config/gptme/config.toml`.

### Example Configuration

```toml
[prompt]
about_user = "I am a curious human programmer."
response_preference = "Don't explain basic concepts"

[env]
# Uncomment to use Claude 3.5 Sonnet by default
#MODEL = "anthropic/claude-3-5-sonnet-20240620"

# API Keys - One of these needs to be set
# If none are set, you'll be prompted on first start
OPENAI_API_KEY = ""
ANTHROPIC_API_KEY = ""
OPENROUTER_API_KEY = ""
XAI_API_KEY = ""
GEMINI_API_KEY = ""
GROQ_API_KEY = ""
DEEPSEEK_API_KEY = ""

# Uncomment to use with Ollama
#MODEL = "local/<model-name>"
#OPENAI_BASE_URL = "http://localhost:11434/v1"

# Tool configuration
#TOOL_FORMAT = "markdown" # Options: markdown, xml, tool
#TOOL_ALLOWLIST = "save,append,patch,ipython,shell,browser"
#TOOL_MODULES = "gptme.tools,custom.tools"
```

### Configuration Sections

#### `[prompt]` Section
Customize the AI assistant's behavior:
- `about_user`: Information about yourself for context
- `response_preference`: How you prefer responses to be formatted

#### `[env]` Section
Environment variables that gptme will use as fallbacks:
- **Model Selection**: Set default LLM model
- **API Keys**: Configure provider credentials
- **Tool Configuration**: Control tool behavior

#### `[mcp]` Section
Configure Model Context Protocol servers:
```toml
[mcp]
# MCP server configurations
# See MCP documentation for details
```

## Project Configuration

### Location
Project configuration is stored in `gptme.toml` in the workspace root directory.

### Purpose
Configure how gptme works within a specific project or workspace.

### Example Configuration

```toml
files = ["README.md", "Makefile", "pyproject.toml"]
prompt = "This is a Python project using FastAPI for web development."
base_prompt = "You are a specialized Python development assistant."
context_cmd = "git status -v"

[rag]
enabled = true
post_process = false
workspace_only = true
paths = ["docs/", "src/"]
```

### Configuration Options

#### Basic Options
- `files`: List of files to always include in context
  - Default: Common project files (README.md, pyproject.toml, package.json, etc.)
- `prompt`: Additional context included in system prompt
- `base_prompt`: Override the default system prompt entirely
- `context_cmd`: Command to generate dynamic context

#### RAG Configuration
Configure Retrieval-Augmented Generation:
```toml
[rag]
enabled = true                    # Enable RAG tool
post_process = false             # Post-process context with LLM
post_process_model = "openai/gpt-4o-mini"  # Model for post-processing
post_process_prompt = ""         # Custom post-processing prompt
workspace_only = true            # Only search workspace directory
paths = []                       # Additional paths to include
```

## Chat Configuration

### Location
Stored as `config.toml` in each chat log directory:
`~/.local/share/gptme/logs/2025-04-23-dancing-happy-walrus/config.toml`

### Purpose
Stores configuration for individual chat sessions:
- Model used
- Toolset configuration
- Tool format
- Streaming/interactive mode settings

### Automatic Management
- Generated automatically when starting new chats
- Loaded when resuming existing chats
- CLI options can override stored settings

## Environment Variables

### Feature Flags

#### Development & Debugging
- `GPTME_CHECK`: Enable pre-commit checks (default: auto-detect)
- `GPTME_PATCH_RECOVERY`: Return file content in patch errors (default: false)
- `GPTME_BREAK_ON_TOOLUSE`: Interrupt generation on tool use (default: true)

#### Context & History
- `GPTME_CHAT_HISTORY`: Enable cross-conversation context (default: false)
- `GPTME_FRESH`: Enable fresh context mode (default: false)

#### Monitoring & Analysis
- `GPTME_COSTS`: Enable cost reporting for API calls (default: false)
- `GPTME_SUGGEST_LLM`: Enable LLM-powered prompt completion (default: false)

### Tool Configuration

#### Text-to-Speech
- `GPTME_TTS_VOICE`: Set TTS voice
- `GPTME_VOICE_FINISH`: Wait for speech completion (default: false)

#### Shell & Commands
- `GPTME_SHELL_TIMEOUT`: Shell command timeout in seconds

### Paths
- `GPTME_LOGS_HOME`: Override default logs folder location

### Boolean Values
All boolean flags accept:
- Truthy: "1", "true", "True", "TRUE"
- Falsy: "0", "false", "False", "FALSE"

## Provider Configuration

### Supported Providers
- **OpenAI**: GPT-4, GPT-3.5, etc.
- **Anthropic**: Claude models
- **OpenRouter**: Access to multiple models
- **XAI**: Grok models
- **Google**: Gemini models
- **Groq**: Fast inference models
- **DeepSeek**: DeepSeek models
- **Local**: Ollama and other local models

### API Key Setup

#### Method 1: Environment Variables
```bash
export OPENAI_API_KEY="your-key-here"
export ANTHROPIC_API_KEY="your-key-here"
```

#### Method 2: Global Configuration
```toml
[env]
OPENAI_API_KEY = "your-key-here"
ANTHROPIC_API_KEY = "your-key-here"
```

#### Method 3: Interactive Setup
If no API key is configured, gptme will prompt you on first run and save it to the global configuration.

### Local Models (Ollama)

```toml
[env]
MODEL = "local/llama2"
OPENAI_BASE_URL = "http://localhost:11434/v1"
```

## Advanced Configuration

### Cross-Conversation Context

Enable context sharing between conversations:

```bash
export GPTME_CHAT_HISTORY=true
```

**Features:**
- Includes summaries from 3 most recent substantial conversations
- Filters out test conversations and short interactions
- Provides continuity for ongoing projects
- Maintains user preferences and communication style

### Pre-commit Integration

Automatic code quality checks:

```bash
export GPTME_CHECK=true  # Force enable
export GPTME_CHECK=false # Force disable
# Auto-detect if .pre-commit-config.yaml exists (default)
```

### Cost Monitoring

Track API usage costs:

```bash
export GPTME_COSTS=true
```

### Custom Tool Modules

Load custom tools:

```toml
[env]
TOOL_MODULES = "gptme.tools,my_custom_tools,another_module"
```

### Tool Allowlist

Restrict available tools:

```toml
[env]
TOOL_ALLOWLIST = "save,patch,ipython,shell"
```

## Configuration Best Practices

### Security
1. **API Keys**: Store in global config or environment variables, not in project files
2. **Tool Restrictions**: Use `TOOL_ALLOWLIST` to limit tool access in shared environments
3. **Computer Tool**: Disable in untrusted environments

### Performance
1. **RAG**: Enable for large codebases to improve context relevance
2. **Chat History**: Enable for better continuity across sessions
3. **Timeouts**: Set appropriate `GPTME_SHELL_TIMEOUT` for your use case

### Development Workflow
1. **Pre-commit**: Enable for code quality enforcement
2. **Project Files**: Configure relevant files in `gptme.toml`
3. **Context Commands**: Use `context_cmd` for dynamic project state

### Debugging
1. **Patch Recovery**: Enable `GPTME_PATCH_RECOVERY` for better error messages
2. **Cost Monitoring**: Enable `GPTME_COSTS` to track usage
3. **Fresh Context**: Use `GPTME_FRESH` to avoid stale context issues

## Troubleshooting

### Common Issues

#### API Key Not Found
- Check environment variables: `echo $OPENAI_API_KEY`
- Verify global config: `cat ~/.config/gptme/config.toml`
- Ensure proper format (no quotes in environment variables)

#### Tools Not Working
- Check tool allowlist: `TOOL_ALLOWLIST` setting
- Verify tool modules: `TOOL_MODULES` configuration
- Install required dependencies (e.g., `pipx install gptme[browser]`)

#### Configuration Not Loading
- Check file permissions on config files
- Verify TOML syntax with a validator
- Ensure proper file locations

#### Performance Issues
- Enable RAG for large projects
- Adjust shell timeouts
- Consider using local models for frequent usage

### Getting Help

- Check the [issue tracker](https://github.com/gptme/gptme/issues)
- Review the [full documentation](https://gptme.org/docs/)
- Join the community Discord for support

---

*For the latest configuration options and examples, visit: https://gptme.org/docs/config.html*
