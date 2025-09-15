# LangGraph Official Documentation

This directory contains the core official documentation for LangGraph, scraped and organized from the official LangGraph documentation website.

## 📁 Contents

### 1. Main Documentation (`01-main-documentation.md`)
**Source:** https://langchain-ai.github.io/langgraph/

The main overview and introduction to LangGraph, including:
- **What is LangGraph:** Low-level orchestration framework for building, managing, and deploying long-running, stateful agents
- **Getting Started:** Installation and basic agent creation
- **Core Benefits:**
  - Durable execution
  - Human-in-the-loop capabilities
  - Comprehensive memory management
  - Debugging with LangSmith
  - Production-ready deployment
- **LangGraph Ecosystem:** Integration with LangSmith, LangGraph Platform, and LangChain
- **Additional Resources:** Links to guides, references, examples, and community resources

### 2. Tutorials - Workflows & Agents (`02-tutorials-workflows-agents.md`)
**Source:** https://langchain-ai.github.io/langgraph/tutorials/workflows

Comprehensive guide covering common patterns for agentic systems:

#### **Core Concepts:**
- **Workflows vs Agents:** Understanding the distinction between predefined code paths and dynamic LLM-directed processes
- **Augmented LLM:** Building blocks including structured outputs and tool calling

#### **Workflow Patterns:**
1. **Prompt Chaining:** Sequential LLM calls with programmatic checks
2. **Parallelization:** Concurrent LLM execution with sectioning and voting
3. **Routing:** Input classification and specialized task routing
4. **Orchestrator-Worker:** Dynamic task breakdown and delegation
5. **Evaluator-Optimizer:** Iterative refinement with feedback loops
6. **Agent:** Tool-calling LLM with environmental feedback

#### **Implementation Examples:**
- Graph API and Functional API implementations for each pattern
- Code examples with both approaches
- LangSmith trace links for debugging
- Pre-built agent options

#### **LangGraph Benefits:**
- Persistence and human-in-the-loop capabilities
- Memory management (short-term and long-term)
- Streaming capabilities
- Production deployment features

### 3. How-Tos - Graph API (`03-how-tos-graph-api.md`)
**Source:** https://langchain-ai.github.io/langgraph/how-tos/graph-api

Detailed technical guide for using LangGraph's Graph API:

#### **State Management:**
- **Define State:** TypedDict, Pydantic models, and dataclasses
- **Update State:** Node functions and state mutations
- **Reducers:** Custom state update processing
- **MessagesState:** Built-in message handling
- **Input/Output Schemas:** Distinct schemas for graph interfaces
- **Private State:** Inter-node data sharing
- **Pydantic Models:** Runtime validation and type safety

#### **Advanced Features:**
- **Runtime Configuration:** Dynamic graph configuration
- **Retry Policies:** Custom error handling and retries
- **Node Caching:** Performance optimization strategies

#### **Graph Structures:**
- **Sequences:** Linear step-by-step execution
- **Branches:** Parallel execution and fan-out/fan-in patterns
- **Loops:** Conditional loops and recursion limits
- **Map-Reduce:** Send API for dynamic worker creation
- **Command API:** Combined state updates and control flow

#### **Development Tools:**
- **Async Support:** Converting sync to async implementations
- **Visualization:** Mermaid diagrams and PNG generation
- **Debugging:** Graph inspection and monitoring

## 🗓️ Scraping Information

- **Scraped on:** September 11, 2025
- **Scraping Method:** Firecrawl MCP Server
- **Format:** Markdown with preserved code examples and formatting
- **Status:** Complete - All requested documentation successfully scraped

## 📋 Summary

This collection provides comprehensive coverage of LangGraph's core functionality:

1. **Foundational Knowledge** - Understanding what LangGraph is and its core benefits
2. **Practical Patterns** - Common workflow and agent patterns with implementation examples
3. **Technical Implementation** - Detailed API usage and advanced features

The documentation is organized progressively from high-level concepts to detailed implementation guides, making it suitable for both newcomers and experienced developers working with LangGraph.

## 🔗 Original Sources

- Main Documentation: https://langchain-ai.github.io/langgraph/
- Tutorials: https://langchain-ai.github.io/langgraph/tutorials/workflows
- How-Tos: https://langchain-ai.github.io/langgraph/how-tos/graph-api

---

*This documentation was scraped and organized to provide offline access to LangGraph's core official documentation for development and reference purposes.*
# LangGraph Official Documentation Archive
## Orchestration API (Project Integration)

In this project, LangGraph orchestrates across Mem0 (memory) and GPTme (tools).

- Endpoint: `POST /orchestrate` on `http://localhost:8080`
- Request (PowerShell example):

```
$body = @{ task = 'create a file called demo.txt with current timestamp and system info'; user_id = 'demo' } | ConvertTo-Json
Invoke-RestMethod -Method Post -ContentType 'application/json' -Uri 'http://localhost:8080/orchestrate' -Body $body
```

- Current flow: planning → memory_search → execution → memory_update
- GPTme integration: the `executor` calls `http://rag_gptme:8090/execute` for real actions
- Mem0 integration: search/add via `http://rag_mem0:8000`
