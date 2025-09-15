# LangGraph Configuration for RAG Framework Orchestration
import os

LANGGRAPH_CONFIG = {
    # LLM Configuration (using OpenRouter like other components)
    "llm": {
        "provider": "openai",
        "model": "gpt-3.5-turbo",
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "api_base": "https://openrouter.ai/api/v1",
        "temperature": 0.1,
        "max_tokens": 2000
    },
    
    # State Management (SQLite for persistence)
    "state": {
        "provider": "sqlite",
        "database_path": "/app/state/langgraph_state.db",
        "table_name": "workflow_states"
    },
    
    # Service Integration Endpoints
    "services": {
        "gptme": {
            "base_url": "http://rag_gptme:8090",
            "health_endpoint": "/health",
            "execute_endpoint": "/execute"
        },
        "mem0": {
            "base_url": "http://rag_mem0:8000",
            "health_endpoint": "/health",
            "add_memory_endpoint": "/add",
            "search_memory_endpoint": "/search"
        }
    },
    
    # Workflow Configuration
    "workflows": {
        "max_iterations": 10,
        "timeout_seconds": 300,
        "enable_human_in_loop": True,
        "auto_save_state": True
    },
    
    # Agent Configuration
    "agents": {
        "planner": {
            "role": "Task planning and decomposition",
            "system_prompt": "You are a strategic planning agent that breaks down complex tasks into actionable steps."
        },
        "executor": {
            "role": "Tool execution coordination",
            "system_prompt": "You coordinate tool execution through GPTme and manage the results."
        },
        "memory_manager": {
            "role": "Memory operations and learning",
            "system_prompt": "You manage memory operations through Mem0 and extract learning insights."
        },
        "supervisor": {
            "role": "Workflow oversight and decision making",
            "system_prompt": "You oversee the entire workflow and make high-level decisions."
        }
    }
}
