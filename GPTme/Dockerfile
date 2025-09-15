FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    tmux \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

# Install GPTme via pipx (recommended method)
RUN pip install pipx
RUN pipx install gptme
RUN pip install fastapi uvicorn httpx

# Ensure GPTme is in PATH
ENV PATH="/root/.local/bin:$PATH"

# App working directory
WORKDIR /app

# Create separate workspace directory for tool operations
RUN mkdir -p /workspace

# Create configuration directory
RUN mkdir -p /root/.config/gptme

# Copy configuration files
COPY config.toml /root/.config/gptme/config.toml

# Copy API server
COPY server.py /app/server.py

# Default to serving the HTTP API; the CLI remains available in PATH
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8090"]
