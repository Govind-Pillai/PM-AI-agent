# PM AI Agent

A multi-agent AI assistant for project managers, built with **CrewAI**, **LM Studio**, and **Streamlit**. It understands natural language requests and routes them to specialized agents — planner, scheduler, reporter, or comms — backed by a RAG pipeline over your project documents.

---

## Features

- **Intent-based routing** — automatically selects the right agent(s) based on your message
- **Planner Agent** — creates tasks, milestones, and WBS breakdowns
- **Scheduler Agent** — manages timelines, dependencies, and deadlines
- **Reporter Agent** — generates status reports, summaries, and changelogs
- **Comms Agent** — drafts notifications for email, Slack, and team updates
- **RAG pipeline** — retrieves relevant context from your project documents (BRD, specs, etc.) using ChromaDB
- **Chat history** — persists conversation history in a local SQLite database
- **Local LLM** — runs fully offline via LM Studio (no cloud API required)

---

## Tech Stack

| Layer | Technology |
|---|---|
| UI | Streamlit |
| Agents | CrewAI |
| LLM | LM Studio (OpenAI-compatible) |
| RAG / Embeddings | LangChain + ChromaDB |
| Storage | SQLite (chat history) |
| Package manager | uv |

---

## Setup

### 1. Prerequisites

- Python 3.13+
- [LM Studio](https://lmstudio.ai/) running locally with a model loaded and the local server enabled

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment

Create a `.env` file in the project root:

```env
LM_STUDIO_BASE_URL=http://localhost:1234/v1
LM_STUDIO_API_KEY=lm-studio
MODEL_NAME=your-model-name
VECTOR_DB_PATH=resources/vector_index
```

### 4. Add project documents (optional)

Drop `.txt`, `.pdf`, or other document files into `resources/raw_docs/` to give the agents context about your project.

### 5. Run

```bash
streamlit run app.py
```

---

## Project Structure

```
pm-ai-agent/
├── app.py                  # Streamlit UI entry point
├── src/
│   ├── agents/
│   │   ├── planner.py      # Project Planner agent
│   │   ├── scheduler.py    # Project Scheduler agent
│   │   ├── reporter.py     # Project Reporter agent
│   │   └── comms.py        # Communications agent
│   ├── orchestrator/
│   │   └── orchestrator.py # Intent classification & CrewAI orchestration
│   ├── rag/
│   │   └── rag_pipeline.py # ChromaDB vector store & retrieval
│   ├── db/
│   │   └── chat_db.py      # SQLite chat history
│   └── utils/
│       └── file_watcher.py # Document ingestion watcher
└── resources/
    ├── raw_docs/           # Source documents for RAG
    ├── vector_index/       # ChromaDB persistent store
    └── chat_history.db     # SQLite database
```

---

## Example Prompts

- `"Create a WBS for the mobile app launch"` → Planner
- `"What are the deadlines for Q3 milestones?"` → Scheduler
- `"Summarize this week's project status"` → Reporter
- `"Draft a Slack message to notify the team about the delay"` → Comms
