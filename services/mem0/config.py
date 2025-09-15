# Mem0 Configuration for RAG Framework Integration
import os

MEM0_CONFIG = {
    # Vector Database Configuration (using Chroma for simplicity)
    "vector_store": {
        "provider": "chroma",
        "config": {
            "collection_name": "rag_memories",
            "path": "/app/data/chroma_db"
        }
    },
    # Embedder configuration: use local Ollama for embeddings to avoid
    # OpenAI/OpenRouter response-shape mismatches inside mem0's OpenAI client
    "embedder": {
        "provider": "ollama",
        "config": {
            # Common Ollama embedding model; adjust if you prefer another
            "model": "nomic-embed-text"
        }
    }
}
