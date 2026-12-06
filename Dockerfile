
FROM python:3.12-slim

# Python environment
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Application directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY . .

# Create non-root user
RUN groupadd --system app && \
    useradd --system --gid app app

USER app

# Start MCP-based LangGraph assistant
CMD ["python", "-m", "graphs.mcp_assistant_graph"]
