# Modular AI Assistant

A modular AI assistant built with Python, OpenRouter, LangChain, LangGraph, and the Model Context Protocol (MCP).

The project demonstrates different approaches to building AI assistants, from manual function calling to agent-based and graph-based workflows, including dynamic tool integration through MCP.

It provides calculator operations, note management, and task management with PostgreSQL-backed storage.

## Features

- OpenRouter integration for language models.
- Manual function calling using the OpenAI Responses API.
- LangChain agent implementation.
- LangGraph-based assistant workflows.
- MCP server and dynamic tool discovery.
- Calculator operations: addition, multiplication, and division.
- Note management: save and read notes.
- Task management: create, list, and complete tasks.
- PostgreSQL database integration using SQLAlchemy.
- Database schema migrations using Alembic.
- Docker and Docker Compose support.

## Architecture

The project contains four assistant implementations:

| Component | Description |
|---|---|
| `main.py` | Manual function calling using the OpenAI Responses API |
| `agents/assistant.py` | LangChain agent using `create_agent` |
| `graphs/assistant_graph.py` | LangGraph workflow with registered LangChain tools |
| `graphs/mcp_assistant_graph.py` | LangGraph workflow with dynamically discovered MCP tools |

### MCP Integration

The MCP server exposes eight tools that can be discovered and called by the assistant.

The MCP client communicates with the server through standard input/output (stdio).

The discovered MCP tools are converted into LangChain tools and registered in the LangGraph workflow.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application runtime |
| OpenRouter | LLM provider |
| OpenAI Python SDK | Responses API integration |
| LangChain | Agent and tool integration |
| LangGraph | Assistant workflows |
| MCP | Tool communication protocol |
| PostgreSQL | Persistent data storage |
| SQLAlchemy | Database ORM |
| Alembic | Database migrations |
| Docker Compose | Container orchestration |

## Requirements

- Python 3.12
- Docker Desktop with Docker Compose
- An OpenRouter API key
- Internet connectivity for model access

## Configuration

Create your environment file:

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS**

```bash
cp .env.example .env
```

Configure the following variables in `.env`:

```env
PROJECT_NAME=Modular AI Assistant

MODEL_NAME=nvidia/nemotron-3-ultra-550b-a55b:free

OPENROUTER_API_KEY=your_openrouter_api_key_here

POSTGRES_HOST=localhost
POSTGRES_DB=modular_ai_assistant
POSTGRES_USER=modular_ai_assistant
POSTGRES_PASSWORD=your_strong_database_password
POSTGRES_PORT=5433
```

`OPENROUTER_API_KEY` and `POSTGRES_PASSWORD` must be configured.

**Database connection notes:**

- For local execution, PostgreSQL is accessed through `localhost:5433`.
- Inside Docker, the assistant connects to PostgreSQL using `postgres:5432`.
- `POSTGRES_PORT` specifies the host port published by Docker Compose.

Never commit your actual `.env` file or expose API keys and database credentials.

## Installation

Clone the repository:

```bash
git clone https://github.com/frdstni/modular-ai-assistant.git

cd modular-ai-assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

## Running with Docker

Docker Compose provides PostgreSQL and the assistant as separate services.

### 1. Configure environment variables

Create `.env` from `.env.example` and set your OpenRouter API key and database password.

### 2. Build the assistant image

```bash
docker compose build assistant
```

### 3. Start PostgreSQL

```bash
docker compose up -d postgres
```

### 4. Run the assistant

```bash
docker compose run --rm -it assistant
```

The assistant startup process automatically:

1. Waits for PostgreSQL to become healthy.
2. Applies database migrations using Alembic.
3. Starts the MCP-based LangGraph assistant.

PostgreSQL data is stored in a named Docker volume and remains available when containers are stopped or recreated.

## Running Locally

After installing dependencies and configuring `.env`, start PostgreSQL:

```bash
docker compose up -d postgres
```

Apply database migrations:

```bash
alembic upgrade head
```

Run the MCP-based assistant:

```bash
python -m graphs.mcp_assistant_graph
```

### Alternative Implementations

The other assistant implementations can be started independently:

**Manual Function Calling**

```bash
python main.py
```

**LangChain Agent**

```bash
python -m agents.assistant
```

**LangGraph Assistant**

```bash
python -m graphs.assistant_graph
```

All implementations use the configured OpenRouter model and registered tools.

## Available MCP Tools

| Tool | Description |
|---|---|
| `add_numbers` | Add two numbers |
| `multiply` | Multiply two numbers |
| `divide` | Divide two numbers |
| `save_note` | Save a note |
| `read_notes` | Retrieve saved notes |
| `create_task` | Create a task |
| `list_tasks` | Retrieve all tasks |
| `complete_task` | Mark a task as completed |

## Database

The application uses PostgreSQL for persistent note and task storage.

Current database tables:

- **notes:** Stores note IDs and text.
- **tasks:** Stores task IDs, titles, and completion status.

SQLAlchemy manages database operations, while Alembic handles schema migrations.

Apply migrations manually:

```bash
alembic upgrade head
```

Docker Compose applies migrations automatically before starting the assistant.

**Note:** LangGraph conversation checkpointing currently uses an in-memory saver. Conversation history is not persisted across application restarts.

## Testing

Run the existing unit tests:

```bash
python -m unittest discover -s tests -v
```

The current tests verify the LangGraph assistant's structure, including its nodes and execution flow.

## Security

- Keep API keys and database credentials in `.env`.
- Do not commit environment files containing secrets.
- The Docker application runs as a non-root user.
- PostgreSQL is published on the local host interface rather than exposed on all network interfaces.