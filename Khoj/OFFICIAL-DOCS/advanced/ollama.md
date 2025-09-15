# Advanced: Ollama

Source: https://docs.khoj.dev/advanced/ollama  
Archived: 2025-09-11T20:19:03-04:00  
Method: Firecrawl (onlyMainContent=true, formats=["markdown"], waitFor=1200, removeBase64Images=true)

---

## Scraped Content

[Skip to main content](https://docs.khoj.dev/advanced/ollama/#__docusaurus_skipToContent_fallback)

On this page

info

This is only helpful for self-hosted users. If you're using [Khoj Cloud](https://app.khoj.dev/), you can use our first-party supported models.

info

Khoj can directly run local LLMs [available on HuggingFace in GGUF format](https://huggingface.co/models?library=gguf). The integration with Ollama is useful to run Khoj on Docker and have the chat models use your GPU or to try new models via CLI.

Ollama allows you to run [many popular open-source LLMs](https://ollama.com/library) locally from your terminal.
For folks comfortable with the terminal, Ollama's terminal based flows can ease setup and management of chat models.

Ollama exposes a local [OpenAI API compatible server](https://github.com/ollama/ollama/blob/main/docs/openai.md#models). This makes it possible to use chat models from Ollama with Khoj.

## Setup [​](https://docs.khoj.dev/advanced/ollama/#setup "Direct link to Setup")

info

Restart your Khoj server after first run or update to the settings below to ensure all settings are applied correctly.

- First Run
- Update

- Docker
- Pip

1. Setup Ollama: [https://ollama.com/](https://ollama.com/)
2. Download your preferred chat model with Ollama. For example,

```codeBlockLines_e6Vv
ollama pull llama3.1
```

3. Uncomment `OPENAI_BASE_URL` environment variable in your downloaded Khoj [docker-compose.yml](https://github.com/khoj-ai/khoj/blob/master/docker-compose.yml#:~:text=OPENAI_BASE_URL)
4. Start Khoj docker for the first time to automatically integrate and load models from the Ollama running on your host machine

```codeBlockLines_e6Vv
# run below command in the directory where you downloaded the Khoj docker-compose.yml
docker-compose up
```

That's it! You should now be able to chat with your Ollama model from Khoj.

- [Setup](https://docs.khoj.dev/advanced/ollama/#setup)

Chatwoot

We are away at the moment

We will be back as soon as possible

Start Conversation

[![Chatwoot](https://app.chatwoot.com/brand-assets/logo_thumbnail.svg)Powered by Chatwoot](https://www.chatwoot.com/?utm_source=docs.khoj.dev&utm_medium=widget&utm_campaign=branding)
