FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    sqlite3 \
    && rm -rf /var/lib/apt/lists/*

# Install LangGraph and dependencies
RUN pip install langgraph langchain langchain-openai langchain-community
RUN pip install fastapi uvicorn requests httpx

# Create working directory
WORKDIR /app

# Create directories for state and configuration
RUN mkdir -p /app/state /app/config /app/workflows

# Copy application files
COPY orchestrator.py /app/
COPY config.py /app/
COPY workflows/ /app/workflows/

# Expose API port
EXPOSE 8080

# Set environment variables
ENV LANGGRAPH_STATE_DIR=/app/state
ENV LANGGRAPH_CONFIG_DIR=/app/config

CMD ["python", "orchestrator.py"]