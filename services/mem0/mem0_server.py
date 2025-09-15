#!/usr/bin/env python3
"""
Mem0 API Server for RAG Framework Integration
Provides RESTful interface for memory operations
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn
import os
import logging
from mem0 import Memory
from config import MEM0_CONFIG

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Mem0 Memory Service", version="1.0.0")

# Initialize Mem0 with configuration
try:
    memory = Memory.from_config(MEM0_CONFIG)
    logger.info("Mem0 initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Mem0: {e}")
    memory = None

# Pydantic models for API requests
class AddMemoryRequest(BaseModel):
    message: str
    user_id: Optional[str] = "default_user"
    agent_id: Optional[str] = "rag_agent"
    metadata: Optional[Dict[str, Any]] = None

class SearchMemoryRequest(BaseModel):
    query: str
    user_id: Optional[str] = "default_user"
    agent_id: Optional[str] = "rag_agent"
    limit: Optional[int] = 5

class UpdateMemoryRequest(BaseModel):
    memory_id: str
    data: str

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    if memory is None:
        raise HTTPException(status_code=503, detail="Mem0 not initialized")
    return {"status": "healthy", "service": "mem0", "version": "1.0.0"}

# Add memory endpoint
@app.post("/add")
async def add_memory(request: AddMemoryRequest):
    """Add new memory from conversation or interaction"""
    try:
        if memory is None:
            raise HTTPException(status_code=503, detail="Mem0 not initialized")
        
        result = memory.add(
            messages=request.message,
            user_id=request.user_id,
            agent_id=request.agent_id,
            metadata=request.metadata or {}
        )
        
        logger.info(f"Added memory for user {request.user_id}, agent {request.agent_id}")
        return {"status": "success", "memories_added": len(result), "details": result}
        
    except Exception as e:
        logger.error(f"Error adding memory: {e}")
        raise HTTPException(status_code=500, detail=f"Error adding memory: {str(e)}")

# Search memory endpoint  
@app.post("/search")
async def search_memory(request: SearchMemoryRequest):
    """Search relevant memories based on query"""
    try:
        if memory is None:
            raise HTTPException(status_code=503, detail="Mem0 not initialized")
            
        results = memory.search(
            query=request.query,
            user_id=request.user_id,
            agent_id=request.agent_id,
            limit=request.limit
        )
        
        logger.info(f"Found {len(results)} memories for query: {request.query[:50]}...")
        return {"status": "success", "memories": results, "count": len(results)}
        
    except Exception as e:
        logger.error(f"Error searching memory: {e}")
        raise HTTPException(status_code=500, detail=f"Error searching memory: {str(e)}")

# Get all memories endpoint
@app.get("/memories")
async def get_memories(user_id: str = "default_user", agent_id: str = "rag_agent"):
    """Get all memories for a user/agent"""
    try:
        if memory is None:
            raise HTTPException(status_code=503, detail="Mem0 not initialized")
            
        results = memory.get_all(user_id=user_id, agent_id=agent_id)
        return {"status": "success", "memories": results, "count": len(results)}
        
    except Exception as e:
        logger.error(f"Error getting memories: {e}")
        raise HTTPException(status_code=500, detail=f"Error getting memories: {str(e)}")

# Update memory endpoint
@app.put("/update")
async def update_memory(request: UpdateMemoryRequest):
    """Update existing memory"""
    try:
        if memory is None:
            raise HTTPException(status_code=503, detail="Mem0 not initialized")
            
        result = memory.update(memory_id=request.memory_id, data=request.data)
        return {"status": "success", "updated": result}
        
    except Exception as e:
        logger.error(f"Error updating memory: {e}")
        raise HTTPException(status_code=500, detail=f"Error updating memory: {str(e)}")

# Delete memory endpoint
@app.delete("/delete/{memory_id}")
async def delete_memory(memory_id: str):
    """Delete specific memory"""
    try:
        if memory is None:
            raise HTTPException(status_code=503, detail="Mem0 not initialized")
            
        memory.delete(memory_id=memory_id)
        return {"status": "success", "deleted": memory_id}
        
    except Exception as e:
        logger.error(f"Error deleting memory: {e}")
        raise HTTPException(status_code=500, detail=f"Error deleting memory: {str(e)}")

if __name__ == "__main__":
    # Start the server
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")