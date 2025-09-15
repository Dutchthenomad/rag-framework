# RAG Framework Build Plan

## Project Overview
**Mission**: Build a containerized, autonomous RAG system using LangGraph + Mem0 + GPTme + Morphik/R2R + Khoj stack for intelligent project management and automation orchestration.

**End Goal**: Single-command deployment (`docker-compose up`) of a fully integrated, persistent memory-enabled AI system.

## System Specifications
- **Host**: Windows 11 Home + WSL2 Ubuntu 24.04.2 LTS
- **Hardware**: AMD Ryzen 5 5500, 32GB RAM, RTX 4060
- **Container Platform**: Docker Desktop 28.4.0
- **Network**: Dedicated `rag_network` for inter-service communication
- **API Provider**: OpenRouter with Llama 3.1-405B for cost-effective inference

## Architecture Overview
```
┌─────────────────────────────────────────────────────────────┐
│                    RAG Framework Stack                      │
├─────────────────────────────────────────────────────────────┤
│ LangGraph (Orchestration) ←→ Mem0 (Memory) ←→ GPTme (Tools) │
│              ↕                    ↕                ↕        │
│    Morphik/R2R (Retrieval) ←→ Khoj (Knowledge Management)   │
├─────────────────────────────────────────────────────────────┤
│              Docker Network: rag_network                    │
│         Persistent Volumes: Data, Logs, Config             │
└─────────────────────────────────────────────────────────────┘
```

## Build Phases

### Phase 1: Foundation Components ⚡ IN PROGRESS
**Objective**: Establish core tool execution and memory persistence layers

#### 1.1 GPTme - Tool Execution Layer ✅ COMPLETED
- **Status**: Fully operational and integration-ready
- **Container**: `rag_gptme` running on `rag_network`
- **Key Features**:
  - OpenRouter API integration (Llama 3.1-405B)
  - Secure tool execution (allowlist: save,append,patch,ipython,shell,browser)
  - Persistent workspace and configuration
  - Cost tracking ($0.01/session monitoring)
- **Integration Points**: Shared logs volume for memory extraction
- **Validation**: ✅ Container builds, API connects, tools execute, persistence works

#### 1.2 Mem0 - Memory Persistence Layer 📋 NEXT UP
- **Status**: Installation guide ready, awaiting implementation
- **Container**: `rag_mem0` with FastAPI server on port 8000
- **Key Features**:
  - RESTful memory API for add/search/update/delete operations
  - Chroma vector database for semantic memory storage
  - Hierarchical memory (user/agent/session levels)
  - GPTme log integration for automatic learning
- **Integration Points**: HTTP API for LangGraph, shared log volumes
- **Validation Targets**: Health checks, memory CRUD operations, persistence

### Phase 2: Orchestration & Retrieval 🎯 PLANNED
**Objective**: Add workflow orchestration and advanced retrieval capabilities

#### 2.1 LangGraph - Multi-Agent Orchestration
- **Status**: Architecture planned, awaiting Mem0 completion
- **Container**: `rag_langgraph` with state management
- **Key Features**:
  - Multi-agent workflow orchestration
  - State persistence and checkpointing
  - Human-in-the-loop capabilities
  - GPTme tool orchestration via API calls
  - Mem0 memory management integration
- **Integration Points**: HTTP APIs to all other services
- **Dependencies**: Mem0 API operational

#### 2.2 Morphik/R2R - Advanced Retrieval
- **Status**: Component evaluation in progress
- **Container**: `rag_retrieval` 
- **Key Features**:
  - Multimodal document processing
  - Knowledge graph construction
  - Hybrid search (vector + graph + metadata)
  - Enterprise knowledge management
- **Integration Points**: API interface for LangGraph queries
- **Dependencies**: Basic orchestration working

### Phase 3: Knowledge Management 📚 PLANNED  
**Objective**: Personal knowledge base and external data integration

#### 3.1 Khoj - Personal Knowledge Assistant
- **Status**: Requirements analysis pending
- **Container**: `rag_khoj`
- **Key Features**:
  - Document ingestion (PDFs, notes, web content)
  - Multi-format search and Q&A
  - Web integration and automation
  - Cross-platform access (web UI, APIs)
- **Integration Points**: Knowledge source for retrieval system
- **Dependencies**: Retrieval system operational

### Phase 4: Production Readiness 🚀 FUTURE
**Objective**: Security, monitoring, and deployment optimization

#### 4.1 Security & Isolation
- [ ] Tool execution sandboxing refinement
- [ ] API authentication and rate limiting
- [ ] Container security hardening
- [ ] Secret management optimization

#### 4.2 Monitoring & Observability
- [ ] Health check endpoints for all services
- [ ] Logging aggregation and analysis
- [ ] Performance metrics collection
- [ ] Cost tracking and optimization

#### 4.3 Deployment & Scaling
- [ ] Single-command deployment validation
- [ ] Backup and restore procedures
- [ ] Configuration management
- [ ] Documentation and user guides

## Current Status & Session Progress

### Completed ✅
- **GPTme Installation**: Full container setup with OpenRouter integration
- **Architecture Foundation**: Docker network and volume strategy
- **Security Framework**: Tool allowlists and API key management
- **Testing Protocols**: Validation procedures for each component

### Active Development 🔄
- **Mem0 Integration**: Installation guide complete, implementation next
- **Component Architecture**: Integration patterns defined

### Next Session Goals 🎯
1. **Complete Mem0 Installation**: Build container, test API, validate memory operations
2. **GPTme-Mem0 Integration**: Test log sharing and memory extraction
3. **LangGraph Planning**: Design orchestration patterns for multi-agent workflows
4. **Architecture Validation**: Confirm component communication and data flow

## Project File Structure
```
rag-framework/
├── BUILD_PLAN.md                 # This file - project roadmap
├── gptme/                        # GPTme service ✅
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── config.toml
│   ├── workspace/               # Persistent file operations
│   ├── logs/                   # Chat logs (shared with Mem0)
│   └── config/                 # Configuration persistence
├── mem0/                        # Mem0 service 📋 NEXT
│   ├── Dockerfile
│   ├── mem0_server.py
│   ├── config.py
│   └── data/                   # Memory database storage
├── langgraph/                   # Future: Orchestration service
├── retrieval/                   # Future: Morphik/R2R service  
├── khoj/                        # Future: Knowledge management
└── docs/                        # Architecture and integration docs
```

## Integration Architecture

### Service Communication
- **Network**: All services on `rag_network` Docker network
- **APIs**: RESTful HTTP interfaces between components
- **Data Sharing**: Docker volumes for logs, configs, and persistent data
- **Service Discovery**: Container name resolution within network

### Data Flow Patterns
1. **User Input** → GPTme (tool execution) → Shared logs
2. **Shared Logs** → Mem0 (memory extraction) → Vector storage  
3. **LangGraph** → API calls → GPTme (actions) + Mem0 (memory) + Retrieval (knowledge)
4. **Knowledge Base** → Retrieval system → LangGraph orchestration

### Security Boundaries
- **Container Isolation**: Each service in separate container
- **Tool Restrictions**: GPTme allowlist for safe operations
- **API Authentication**: Planned for production phase
- **Secret Management**: Environment variables with .env files

## Key Decisions & Rationale

### Container-First Approach ✅
**Decision**: Containerize from initial installation rather than local setup
**Rationale**: 
- Eliminates dependency conflicts with existing conda environments
- Ensures consistent deployment across development/production
- Enables easy scaling and service management
- Simplifies integration testing and rollback procedures

### OpenRouter API Integration ✅  
**Decision**: Use OpenRouter instead of direct OpenAI API
**Rationale**:
- Cost-effective access to premium models (Llama 3.1-405B)
- Consistent API interface across multiple providers
- Reduces vendor lock-in for future model switching

### RESTful Service Architecture ✅
**Decision**: HTTP APIs between all components  
**Rationale**:
- Language-agnostic integration (Python, JS, etc.)
- Standard debugging tools (curl, Postman)
- Easy to monitor and scale individual services
- Clear separation of concerns

### Phased Integration Strategy ✅
**Decision**: Build and validate components individually before integration
**Rationale**:
- Isolates failure points for easier debugging
- Allows parallel development where possible
- Ensures solid foundation before complexity increases
- Enables incremental testing and validation

## Risk Management

### Current Risks & Mitigations
- **Resource Constraints (32GB RAM)**: Monitor usage, optimize model loading
- **Integration Complexity**: Phased approach with validation checkpoints  
- **API Rate Limits**: Cost monitoring, local model fallback planning
- **Container Performance**: Benchmark and optimize resource allocation

### Success Metrics
- [ ] All services start with single command
- [ ] Components communicate successfully via APIs
- [ ] Memory persists across container restarts  
- [ ] Tool execution works with security boundaries
- [ ] Knowledge retrieval integrates with orchestration
- [ ] System demonstrates autonomous learning capabilities

---

**🎯 Current Focus**: Complete Mem0 installation and validate GPTme-Mem0 integration  
**📋 Next Milestone**: Working memory system that learns from GPTme conversations  
**🚀 Vision**: Autonomous RAG system capable of complex project management and learning