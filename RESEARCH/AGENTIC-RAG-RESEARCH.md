Agentic RAG Open-Source Projects on GitHub
Memory Systems

Mem0 (GitHub: mem0ai/mem0) – Universal long-term memory layer for LLM agents. Mem0 provides hierarchical memory (user-level, session-level, and global agent memory) to persist knowledge across conversations
github.com
. It offers an API/SDK (Python/JS) that developers can self-host or use via a managed cloud service
github.com
.

Tech stack & Model support: Python library with backend-agnostic design. Default uses OpenAI API, but it supports open models (configurable to local LLMs via provided interfaces)
github.com
. Data is stored in an embedded vector DB, with LLM-driven summarization for efficient recall.

Maturity: Production-grade (active development with 1.7k+ commits). It’s well-documented and even has a research benchmark showing 90% token reduction vs. naive context memory
github.com
.

Strengths: Multi-level memory for personalization, self-improving storage, and proven scalability (faster, more accurate than basic context stuffing)
github.com
. Easy to integrate via pip and works with popular frameworks (LangChain, etc.).

Limitations: Relies on an LLM to generate memory embeddings/summaries, with OpenAI as default (requires extra setup to run entirely offline). Also, being a separate service layer, it introduces complexity in deployment (though an “OpenMemory” local server is provided for privacy).

Agentic Orchestration Frameworks

AG2 (AutoGen) – Open-Source AgentOS for multi-agent collaboration. Evolved from Microsoft’s AutoGen, AG2 is a Python framework for composing multiple LLM agents that converse and cooperate on tasks
github.com
. It supports autonomous agents as well as human-in-the-loop workflows. Agents can message each other, use tools, and follow structured conversation patterns to plan and delegate subtasks
github.com
github.com
.

Tech stack & Models: Python (available via pip install ag2). Works with OpenAI models by default but is configurable for other backends (via OpenAI-compatible API endpoints or community-driven LLM connectors). Requires Python 3.10+.

Maturity: Production-ready (actively maintained by volunteers, with thousands of commits). AG2 has extensive docs and examples, and it’s backed by academic work (ICLR 2025 paper on agentic workflows) – reflecting a robust foundation
github.com
.

Strengths: High-level abstractions for multi-agent conversations and easy tool integration. Provides recovery mechanisms (agents can restart or adjust if a task fails) and allows complex agent designs (e.g. an AssistantAgent paired with a UserProxyAgent for self-feedback)
github.com
. Strong community support (Discord, etc.).

Limitations: Heavily message-based – complex state or memory beyond conversation must be managed via external components. Also, while open-source, it often presumes availability of API-driven models (using config files for keys)
github.com
 – using truly local models might need additional adaptation.

LangGraph – Resilient agents orchestrated as graphs. LangGraph (by the LangChain team) is a low-level framework to build stateful, long-running agent workflows using a graph abstraction
github.com
. It treats an agent’s decision process as a directed graph of nodes (tools, memory, decision points), enabling durable execution (resume on failure), rich memory (short-term scratchpad + long-term storage), and easy human oversight
github.com
. Crucially, it’s designed for persistent agents that run continuously and handle complex tasks beyond simple Q&A.

Tech stack & Models: Python library (MIT-licensed). Integrates tightly with LangChain’s ecosystem for tools and model integrations
github.com
. Supports any model that LangChain supports – from local open-source LLMs (Llama-family via HuggingFace or API wrappers) to API models (OpenAI, Anthropic). Also offers a JS/TypeScript version for cross-platform needs
github.com
.

Maturity: Production-focused (used by companies like Replit & Elastic)
github.com
. It’s part of LangChain’s suite (18k+ stars) and benefits from that community. Launched in mid-2023, it’s actively updated with a full platform (LangGraph Studio & deployment server) for enterprise use
github.com
.

Strengths: Emphasizes reliability – agents can survive crashes and continue where they left off
github.com
. Built-in comprehensive memory modules and debugging/monitoring via LangSmith
github.com
. Excellent for complex automations that need multi-step planning, tool use, and even team-of-agents setups.

Limitations: As a lower-level framework, it has a learning curve – developers must design their “agent graphs” explicitly. Also, being tied to LangChain means additional dependency weight; the full power comes with LangChain’s infrastructure (which might be overkill for simple tasks).

CrewAI – Lightweight multi-agent workflow orchestrator. CrewAI is a standalone framework for coordinating role-playing AI agents that work together on tasks
github.com
. It introduces the concepts of Crews (autonomous agent teams) and Flows (scripted sequences/logic), letting you mix free-form agent autonomy with precise control flows
github.com
. CrewAI uses YAML/JSON configs to define agent roles and task parameters, and a Python SDK to define how tasks are executed (sequentially, or with a manager agent in hierarchical mode)
github.com
github.com
.

Tech stack & Models: Python library (crewai CLI) with no external heavy dependencies. Open-weight friendly: it’s independent of LangChain and supports connecting to local LLMs via wrappers like Ollama or LM Studio
github.com
github.com
. By default it expects an OpenAI-compatible API key, but you can configure any model source (OpenAI, Azure, local servers).

Maturity: Emerging but actively developed (as of 2025, growing community with dedicated docs and examples). Marketed as production-ready, it prioritizes performance and consistency across runs
github.com
. Documentation highlights 100k+ “certified developers” (possibly a community stat) and provides several real-world templates (e.g. Trip Planner, Stock Analysis)
github.com
.

Strengths: Lean and fast – minimal abstraction overhead and no LangChain dependency
github.com
. Allows deep customization: developers can tweak internal prompts or agent behaviors easily
github.com
. The hierarchical planning mode (auto-assigning a manager agent to oversee others) is great for complex tasks that need coordination and validation
github.com
.

Limitations: Newer project means smaller ecosystem. Lacks the rich tool library that LangChain-based frameworks have (though it can integrate external tools via its plugin system). Also, its reliance on config files may be less interactive for dynamic agent creation (more setup overhead upfront).

MetaGPT – “AI Company” framework with multiple GPT roles. MetaGPT turns a one-line project request into an orchestrated multi-agent workflow, simulating a software startup team
github.com
. It assigns specialized roles like Product Manager, Architect, Project Manager, and Developer (each an agent powered by an LLM), following standard operating procedures (SOPs) to produce artifacts (user stories, specs, code, etc.)
github.com
. In essence, it’s an agentic pipeline for iterative project development in natural language.

Tech stack & Models: Python with Node.js auxiliary (requires Node/Pnpm for certain setup). It is configured via YAML (e.g., config2.yaml) where you specify the LLM backend: supports OpenAI (GPT-4/3.5) by default, or Azure/Ollama/others by specifying api_type and endpoints
github.com
. This means you can plug in local OpenAI-style APIs (like Ollama serving Llama2) for open models. Provides a CLI and also Python API for programmatic use.

Maturity: High-profile prototype. It gained significant attention (trending on GitHub in 2023) and has continued to evolve with new features (the team has released research papers and a productized version “MGX”)
github.com
. It’s fairly stable for the primary use-case (code generation projects) and has an active community on Discord.

Strengths: Unique in focusing on structured multi-agent collaboration – it comes with predefined agent role prompts and a workflow that actually writes code. Good extensibility: users can create new roles or modify SOPs. For project-based tasks, it provides a huge head start (encodes a lot of domain know-how).

Limitations: Niche focus – optimized for software/web development scenarios, so using it for other domains may require extensive prompt re-engineering. It’s also a heavier setup (multiple agents and dependencies like Node, browser control, etc.), so not as lightweight for simple tasks. Memory persistence between runs is limited (focuses on the single project lifecycle).

(Other notable agent frameworks: SuperAGI (an open platform with a GUI for agent management, geared towards autonomous task execution with memory and tool plugins) and Camel (research project on role-playing agents) are also worth mentioning. They are active open-source efforts, but the ones above represent the most robust or novel approaches as of 2025.)

Retrieval-Augmented Generation (RAG) Frameworks

LlamaIndex (GPT Index) – Framework for hybrid retrieval pipelines. LlamaIndex provides a flexible toolkit to connect LLMs with your data through indices, enabling multi-step retrieval and query planning. It supports combining vector searches with structured queries (e.g. SQL or knowledge graph lookups) in one flow
medium.com
. Developers can build indices over documents, tables, or graphs, and the framework will route LLM queries to the appropriate retriever or even break queries into sub-questions.

Tech & Models: Python library that interfaces with local vector stores (FAISS, Chroma, etc.) and graph databases (e.g. Neo4j)
docs.llamaindex.ai
. It’s LLM-agnostic – integrates with open-source models via HuggingFace or API (and can use OpenAI/Anthropic as well). Often used with Llama-family models for fully local RAG.

Maturity: Production-ready. It’s widely used in open-source RAG projects and has commercial backing (LlamaIndex is developed by a startup). Continuous updates in 2023–2025 added features like a property graph store and context-aware query engines.

Strengths: Extremely extensible – you can define custom retrievers or graph traversals, and the engine can do things like query expansion or use GPT to generate structured queries (Cypher/SQL) for symbolic retrieval. Good documentation and examples (for QA bots, chat with documents, etc.).

Limitations: The flexibility can come at the cost of complexity – tuning the indices and retrievers for optimal performance may require expertise. Also, by itself it’s a library, not a full solution – often paired with LangChain or other orchestration when building an end-to-end agent.

Haystack – Modular end-to-end RAG pipeline. Haystack is an established open-source framework by deepset for building QA systems and RAG applications
cake.ai
. It offers a pipeline architecture where you can chain components: document loaders, retrievers (BM25, DPR, embedding models), readers (LLMs for generating answers), and even agents for multi-hop reasoning. It’s designed to be production-grade, with support for scaling (document stores like Elasticsearch or Weaviate) and monitoring.

Tech & Models: Python, with support for HuggingFace models (for retrieval or reading) and APIs. It can work with open models like local transformers for extractive QA or generator models like FLAN, as well as OpenAI APIs. Uses standard vector DBs and supports file converters for PDF, etc.

Maturity: Very high – it’s been around since 2019 and is used in many enterprise applications. There’s a large community, and it’s well-documented. Recent versions added an “Agent” node that can use an LLM to decide which tools/pipes to invoke, bringing agentic behavior into the retrieval pipeline.

Strengths: Proven reliability and modularity
cake.ai
. You can start simple (e.g. one retriever + one reader) and then incrementally enhance (add a re-ranker, or a secondary knowledge source). It’s one of the best choices when you need a full-stack pipeline including data ingestion, query processing, and result generation.

Limitations: Compared to newer frameworks, it might feel heavyweight. The learning curve for the pipeline API is moderate. Also, the agent capabilities are not as elaborate as specialized agent frameworks (the agent is mainly for tool selection in a fixed pipeline, not free-form autonomous agents).

R2R (Retrieval to Response) – Agentic retrieval system with multi-stage querying. R2R is an advanced open-source RAG system focused on complex queries and agent-driven retrieval
cake.ai
. It implements a multi-step retrieval strategy: the LLM can iteratively refine its query, retrieve more documents, and reason which information to use. R2R provides a RESTful API to ingest documents and perform queries, aiming to be a plug-and-play backend for agentic question-answering.

Tech & Models: Primarily Python (backend server). It’s model-agnostic for embeddings and LLMs — you can configure it to use local embedding models and local LLMs, or OpenAI endpoints. Comes with a web dashboard for monitoring pipelines
github.com
.

Maturity: Production-oriented but relatively new. It’s under active development by SciPhi Labs, with a V3 release as of 2025 and growing adoption (popular on Reddit for self-hosted QA)
reddit.com
. The design is scalable (built to handle large document corpora and concurrent queries in real deployments).

Strengths: Powerful retrieval logic out of the box – it can handle “deep” questions by breaking them down (e.g., retrieve broad info then drill down into specifics)
medium.com
. Suitable for enterprise knowledge bases where a single round of retrieval might miss the answer. Also, the fact it’s a self-contained server with APIs makes integration into applications straightforward.

Limitations: As a specialized system, it’s less hackable than a library like Haystack or LlamaIndex. You operate it via its API or SDK, meaning less flexibility in customizing the internal agent’s reasoning. Setup (with databases for docs, etc.) can be non-trivial. It also assumes an agentic query planner that might not generalize to all tasks (best for Q&A style interactions).

Morphik – Multimodal RAG with knowledge graphs for enterprise. Morphik is an open-source stack designed to handle visually-rich and structured data in RAG
github.com
github.com
. It can ingest not just text, but images, PDFs with complex layouts, diagrams, etc., and make them searchable. Morphik’s pipeline builds a knowledge graph from documents and enables hybrid search: vector similarity, metadata filters, and even understanding of visual content (e.g. reading text in images, understanding charts)
github.com
.

Tech & Models: Python backend with heavy use of PyTorch and multimodal models (for OCR, image embeddings). Stores data in Postgres (vector extension) or LanceDB. Provides a web UI and API. For LLM integration, it supports local models via Ollama and can interface with any OpenAI-compatible endpoints for generation
github.com
github.com
.

Maturity: Active startup project (YC company) – open-source with a hosted option. Frequent updates (as of mid-2025, they rolled out major optimizations for query speed
github.com
). It’s production-ready in the sense that it aims to replace a tangle of separate OCR, vector DB, and QA components with one integrated system.

Strengths: Excels at enterprise knowledge management use-cases – e.g. searching engineering manuals that have schematics and tables, or enabling an agent to read a slide deck. The built-in knowledge graph builder can capture relationships in data for more symbolic reasoning. Also offers unique features like cache-augmented generation (to reuse prior results and cut down on repeated processing)
github.com
.

Limitations: It’s a heavier system, requiring multiple ML models (for OCR, etc.) which means higher resource usage. Setup is a bit involved (Docker deployment is available to ease this). And while it supports agentic use, it’s primarily a data layer – you’d use it alongside an agent framework to actually drive an autonomous agent’s actions.

txtai – All-in-one vector search and NLP toolkit. txtai bundles a vector database, embeddings engine, and text processing pipeline in one Python package
cake.ai
. It simplifies adding semantic search or QA to applications – you can index text or PDFs, then query in natural language and get relevant chunks or answers. While not an “agent framework”, txtai can be a handy component in an agentic system’s memory/retrieval subsystem. It’s lightweight and can run entirely locally.

Tech & Models: Python, built on top of HuggingFace transformers and FAISS for vectors. Provides APIs to use local transformer models for embedding or use sentence-transformers, etc. Also has REST API mode.

Maturity: Stable – has been around for a few years with steady improvements. Not as high-profile as others, but has users due to its simplicity.

Use Case Strength: Easiest way to get semantic search up quickly without managing separate DB and embedding model – ideal for personal or small-scale knowledge bases. However, it lacks the multi-hop agent reasoning of the more complex systems above
cake.ai
.

Tool Execution Layers

GPTme – Terminal-based agent with full tool suite. GPTme is a chat-style CLI that equips AI models with a range of local tools
gptme.org
. It allows the assistant to run shell commands, execute Python code, read/write files, browse the web, and even control GUI applications (via an optional “Computer” tool)
gptme.org
gptme.org
. In practice, GPTme turns your terminal into an “AI agent sandbox” where the model can not only converse, but take actions on your machine. It supports both a terminal UI and a web GUI.

Tech & Models: Python package (pipx install gptme). Model compatibility: very broad – use OpenAI API, Anthropic, OpenRouter, or local models via Llama.cpp and Ollama
gptme.org
. It has a model manager to easily switch models at runtime (/model command in the chat)
gptme.org
. Tool use is implemented through a plugin-like system (with commands like /tools to list and enable tools)
gptme.org
gptme.org
.

Maturity: Quite robust. It’s an open-source project with frequent updates, including an automated test suite and even a GitHub bot integration for AI-assisted code reviews
gptme.org
. Many convenience features (like auto-complete, persistent conversations, etc.) show it’s polished for daily use.

Strengths: Extensibility – adding a new tool is straightforward (tools are Python classes), and many community-contributed tools exist. It can maintain conversation context and even run long-lived agents with memory (there’s an agent template for building persistent agents)
gptme.org
. Crucially, it emphasizes security: it will ask for confirmation before running potentially dangerous commands, preventing reckless actions.

Limitations: Being CLI-based, it’s oriented to power users; it might not fit as a backend service without modifications (though a RESTful mode exists)
gptme.org
. Also, giving an AI access to your shell is inherently risky – GPTme mitigates this with confirmations, but users must still supervise. Finally, heavy use of tools can be slow if the model is remote (due to many back-and-forth API calls).

Open Interpreter – Natural language interface to your computer. Open Interpreter is an open-source alternative to OpenAI’s Code Interpreter, letting an LLM run code and control the system locally
github.com
. After installation, you can chat via the interpreter CLI – the model will execute any Python/JS/shell code needed to fulfill your request, with results returned in the chat
github.com
. It can, for example, generate a plot from data, manipulate files, or use the network (it can launch a headless Chrome for web tasks)
github.com
.

Tech & Models: Python (AGPL-3.0). Uses a controller that weaves between the LLM and a local exec environment. By default it leverages OpenAI GPT-4 (the original version), but it now supports LiteLLM integration to use other providers or local APIs
github.com
github.com
. You can point it at an OpenAI-compatible local model server (like api_base=http://localhost:port) to use Llama 2 or others.

Maturity: High community interest, with 3k+ commits. It’s on the verge of a 1.0 release as of late 2025
github.com
. There’s an experimental desktop app in the works. It’s fairly stable for many tasks, but as with any code execution AI, odd edge cases can arise.

Strengths: Seamless code execution – the agent writes code to solve problems, which is often more reliable than instructing an external tool via text. It effectively gives you a powerful programming co-pilot that can directly act (e.g., analyze a dataset, then open a web page with results). Unlike cloud sandboxes, it has no time or resource limits
github.com
github.com
.

Limitations: Focused on single-agent operation (it doesn’t have multi-agent or complex planning – it’s basically one very capable agent). Also, security is a concern: it attempts to warn/confirm before running code that can do harm
github.com
, but the user must be cautious about instructions given. Lastly, using a large model like GPT-4 via API can be expensive for long sessions (though local model support can mitigate that).

smolAgents – Minimal agents that “think” in code. smolAgents is a lightweight library from Hugging Face that enables building code-centric agents in just a few lines of Python
github.com
. The core idea: the agent’s reasoning and actions are expressed as code (Python) which can be executed in a sandbox. For example, a CodeAgent might tackle a task by writing a short Python script to compute an answer. smolAgents provides the scaffolding for this, with first-class support for sandboxed execution and easy sharing of agents.

Tech & Models: Python library (smolagents). It keeps things simple – the entire agent logic is ~1000 LOC
github.com
. It uses Hugging Face’s Inference API or transformers for model support, and is model-agnostic: you can use local models (via HF Transformers, Ollama) or any cloud model via a unified interface (LiteLLM integration)
github.com
github.com
. Tools are integrated via the MCP (Model-Controlled Pipeline) protocol and LangChain tool specs, or even by treating HF Spaces as tools
github.com
.

Maturity: Released in 2024 with a splash (official HF blog post) and now under active development (hundreds of commits, many community contributions). It’s still labeled experimental but is usable; many example agents (web search, math, etc.) are provided.

Strengths: Extremely simple API – you can stand up an agent with a few imports and agent.run("task"). No complex classes to inherit or orchestrators to configure. By focusing on code-writing agents, it naturally leads to clear, step-by-step task-solving behavior (and you can inspect the code the agent writes). Security is addressed via multiple sandbox options (E2B cloud sandbox, Docker, or even Pyodide for fully restricted execution)
github.com
. Also, built-in integration with HuggingFace Hub lets you publish and reuse agents easily
github.com
.

Limitations: The simplicity means it’s not as feature-rich as others – if you need multi-turn conversational agents or complex memory, you’d have to extend it yourself. It’s geared towards coding tasks and quick tool use; for more general dialog or long-term autonomy, smolAgents might require pairing with a broader framework. Additionally, as a new project, expect some rough edges in documentation and API stability.

Knowledge Management & PKM Tools

Reor – Local-first AI note-taking app with built-in RAG. Reor is a desktop app (open-source, AGPL) that serves as a second brain with AI
github.com
. It features an Obsidian-like markdown editor and automatically indexes all your notes for semantic search and cross-referencing
github.com
. Reor runs language models locally to enable asking questions about your notes and getting answers with cited sources. It also auto-suggests links between related notes using vector similarity. In essence, your notes become a queriable knowledge base with an AI assistant.

Tech & Models: Built with Electron (JavaScript/TypeScript) for the UI, plus Python under the hood for AI/ML tasks. It leverages Ollama and Transformers.js – meaning you can download and run Vicuna, Llama-2, etc. on-device for both embedding and generation
github.com
. Uses LanceDB (a local vector DB) to store embeddings of notes. Everything runs on your machine, though you can also connect Reor to OpenAI API or other endpoints if desired
github.com
.

Maturity: Actively maintained (8k+ stars, frequent releases). It launched in early 2024 and has quickly evolved; it’s already quite usable on Mac, Windows, Linux. The dev team is adding features rapidly (e.g. better UIs, integrations with other note systems via import).

Strengths: Privacy and control – all data stays local, aligning with the PKM philosophy. The out-of-the-box experience is great for note-takers: just write notes and the AI will help find connections and answer questions using them. It supports basically unlimited notes and uses RAG to give sources, which is critical for trust. For developers, it’s a glimpse at how one might integrate an agent into personal workflows seamlessly (the “human + AI co-writing” aspect)
github.com
.

Limitations: As a desktop app, it’s not a headless service easily integrated into other agent frameworks (it’s meant to be used interactively). It currently focuses on text notes (support for images or other media in notes is limited). Also, being electron-based, it can be resource-heavy if your vault of notes is very large or if running big models locally.

Khoj – Self-hosted AI personal assistant/second-brain. Khoj is an ambitious open-source project that acts as a personal AI platform. It can answer questions from your imported documents (PDFs, notes, etc.), connect to the internet for live information, and even execute automations or custom “agents” you design
github.com
github.com
. Think of Khoj as a layer on top of your knowledge + the web, accessible via chat interfaces (it has a web app, Obsidian plugin, and even WhatsApp integration). You can create multiple agents with different personas or tools using Khoj’s configuration.

Tech & Models: Python backend (FastAPI server). It integrates with a wide range of models – local or remote. For example, you can plug in Llama 2 via llama.cpp, OpenAI GPT-4 via API, Anthropic Claude, Mistral, etc. (the project maintains an adapter for many providers)
github.com
. For document Q&A, it uses embeddings (likely via sentence-transformers or similar) and supports many file types (PDF, Word, Notion export, images with OCR). Also includes text-to-speech and image generation via plugin.

Maturity: High – over 5k commits, and they offer a cloud service in addition to self-hosted, indicating a stable core. Khoj was a YC startup in 2023 and has a growing user base. It’s fairly user-friendly to install (Docker or one-line script) and has extensive docs for setup and usage.

Strengths: Comprehensive feature set: one system gives you chat with your files, web search integration, automation scripting, and multi-platform access
github.com
github.com
. It’s like having your own ChatGPT that also knows your data and can take actions (send emails, summarize daily info, etc.). The flexibility with custom agents means you can tailor it to roles (e.g. an agent that is your “project manager” vs one that is a “research analyst”, each with separate knowledge bases and tool permissions)
github.com
github.com
.

Limitations: With breadth comes complexity – it can be overkill if you only need a specific function (e.g. just Q&A on docs; in that case a smaller tool might suffice). Running everything locally (especially larger models for chat + embeddings) can strain hardware, so one might need to use API models for best performance, which introduces cost. Also, Khoj’s many moving parts mean you have to spend time configuring it to get the most out of it (fine-tuning which docs are indexed, setting up agent rules, etc.).

(Other PKM mentions: There are Obsidian and Logseq plugins that integrate LLMs, and projects like Ollama and LM Studio provide local model backends that can pair with the above tools. However, Reor and Khoj represent the forefront of open-source PKM with agentic AI integration.)

Conclusion – Recommended Projects for an Autonomous RAG Agent

To build a cutting-edge autonomous RAG system with persistent memory and tool use, a combination of the above projects is ideal. For orchestration, a framework like LangGraph or AG2 AutoGen provides a solid backbone for multi-agent planning and fail-safe execution. These can be augmented with Mem0 for long-term memory, giving your agents recollection of past interactions beyond the context window. On the retrieval side, Morphik (for complex, multimodal data) or R2R (for advanced multi-step querying) would ensure your agent can fetch and reason over knowledge effectively. When it comes to taking actions, GPTme offers a ready-made agent tool layer for executing code, web browsing, and more in a controlled environment. Finally, to integrate personal or organizational knowledge, a PKM solution like Khoj can serve as the interface to your own data, turning your agent into a true personal assistant.

In summary, the most promising open-source stack might look like: LangGraph + Mem0 + Morphik/R2R + GPTme + Khoj, stitching together orchestration, memory, retrieval, action, and personal knowledge. Each of these is production-quality and open-source (permissive licenses), with support for local models (Llama-2, etc.) – ensuring you can build a powerful autonomous AI entirely on open infrastructure. Such a stack would empower an AI “project concierge” that can plan tasks, remember and learn, retrieve information intelligently, and interact with the world, all while respecting privacy and enabling full extensibility.

🧭 Deep Research Prompt: Agentic RAG Open-Source Projects on GitHub
🎯 Objective

Identify and evaluate the most promising open-source GitHub projects (plus arXiv-linked repos if code is available) that enable or empower agentic RAG systems with persistent memory, orchestration, and automation capabilities.

Focus on projects that can serve as the foundation for building autonomous, evolving AI agents that act as personal project directors, concierges, and automation orchestrators.

📂 Research Scope & Categories

Memory Systems

Projects enabling long-term, structured, hierarchical memory (vector + graph stores, episodic memory, self-updating knowledge bases).

Examples: Mem0, OpenMemory, custom LangChain memory extensions.

Agentic Frameworks

Multi-agent orchestration frameworks with planning, delegation, tool integration, and recovery mechanisms.

Examples: AutoGen, LangGraph, CrewAI, MetaGPT.

RAG (Retrieval-Augmented Generation)

Projects advancing agentic RAG: multi-step retrieval, query reformulation, hybrid retrieval (vector + graph + symbolic).

Must support open-weight models (Llama, Mistral, Phi, etc.) and ideally also work with API-based models (OpenAI, Anthropic) for flexibility.

Tool Execution Layers

Systems for secure execution of shell, Python, browser, GUI, or automation commands.

Examples: gptme, Open Interpreter, smolagents.

Knowledge Management & PKM

Open-source PKM (personal knowledge management) tools with RAG/agent integrations, knowledge graphs, and self-organizing memory.

Examples: Reor, Khoj.

🔑 Research Guidelines

Primary filter: GitHub repos (production-grade or active).

Secondary: arXiv-linked repos/prototypes if they provide usable code.

Skip: theory-only papers with no working code.

Tech stack priority:

Open-weight LLM compatibility (Llama, Mistral, Phi).

Flexible embedding backends (HuggingFace, Ollama, OpenAI).

Interoperability with LangChain/LangGraph ecosystems.

Maturity balance:

Emphasize production-ready tools for immediate use (robust, documented, active communities).

Also surface research prototypes with innovative ideas in memory, orchestration, or retrieval (flag clearly as prototypes).

Evaluation dimensions:

Installation ease (Docker, pip, etc.)

API/CLI/GUI accessibility

Model compatibility (open-weights vs API-only)

Extensibility for agents & automation

Community activity (stars, forks, contributors, issues)

Suitability for local-first deployment, with possible scale to cloud.

📊 Expected Output

Curated list of top candidate projects, grouped by category (Memory, Orchestration, RAG, Tooling, PKM).

Each entry should include:

GitHub repo link (and arXiv link if relevant)

One-paragraph description of what it does

Tech stack and model compatibility (open-weights vs API)

Maturity level: Production-grade or Prototype

Notable strengths / limitations

Conclude with a shortlist recommendation of the most promising projects to serve as the backbone for building an autonomous, agentic RAG system with persistent memory and automation.

**THE FOLLOWING IS THE ORIGINAL PROMPT USED ON GPT5 RESEARCH TO OBTAIN THIS DOC:

1. scope: github vs arxiv vs prototypes

primary focus: yes, GitHub-hosted projects should be the anchor — they’re practical, inspectable, and usually have active community/dev activity.

secondary include: repos linked from arXiv or papers are valuable if they provide working code (sometimes the “prototype” repos are just barely usable, but they can point to cutting-edge directions).

skip purely theoretical papers without any accessible repo unless they’re foundational to how agentic RAG is evolving.

👉 so: github first, arxiv-linked if they have code, and ignore code-less theory.

2. preferred tech stack / model compatibility

depends on your build priorities, but here’s a hierarchy:

open-weight models (Llama, Mistral, Phi, etc.)
why: free, local, customizable, avoids API quotas. integrate easily with frameworks like LangChain, LangGraph, CrewAI, AutoGen.

api-based models (OpenAI, Anthropic, etc.)
why: strong performance, easy plug-in, widely supported. useful for benchmarking and quick prototyping.

embedding flexibility
make sure projects support interchangeable embedding backends (OpenAI, HuggingFace, Ollama, local sentence-transformers).

👉 so: prioritize open-weight compatibility, but note when projects also support OpenAI APIs.

3. production-grade vs research prototypes

production-grade: these are gold if you want to actually deploy your concierge/automation director (think CrewAI, LangGraph, gptme).

research prototypes: worth including when they experiment with novel memory architectures, self-reflection, or orchestration (often not polished, but rich in ideas).

👉 I’d recommend: a mix, but lean heavier on production-grade for your immediate needs (local concierge, persistent memory, automation). still, flag interesting prototypes so you can borrow ideas later.

✅ summary of adjustments:

anchor on GitHub repos. include arXiv-linked only if there’s real code.

prioritize open-weight compatibility (Llama/Mistral), but note OpenAI-only projects.

focus mainly on production-ready tools, with a curated side list of research prototypes for inspiration.