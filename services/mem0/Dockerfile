FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install Mem0 open source
RUN pip install mem0ai
# Add Ollama client for local embeddings provider support
RUN pip install ollama

# Install additional dependencies for vector databases and API
RUN pip install qdrant-client chromadb fastapi uvicorn

# Create working directory
WORKDIR /app

# Create configuration directory
RUN mkdir -p /app/config /app/data

# Copy application files
COPY config.py /app/
COPY mem0_server.py /app/

# Expose API port
EXPOSE 8000

# Set environment variables
ENV MEM0_DATA_DIR=/app/data
ENV MEM0_CONFIG_DIR=/app/config

CMD ["python", "mem0_server.py"]
