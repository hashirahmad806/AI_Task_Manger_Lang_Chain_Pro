### Ui Design
 `1 app.py `

 `2 agent.py ==>[llm ,tools] `

`3 tools.py  ==>  For Data base   CRUD    Create Read  Update  Delete`

`4 Database.py`





# AI Task Manager (LangChain Pro)

An AI-powered conversational task and to-do management application designed with **LangChain**, **LangGraph**, **Streamlit**, and **SQLAlchemy**. Instead of clicking through manual forms, users manage tasks through natural-language instructions interpreted by an LLM agent backed by structured database CRUD tools.

> **Project Status:** Active Work in Progress — the database schema (`Src/db/db.py`) and initial task-creation tool (`Src/tools/tools.py`) are in place, while the remaining CRUD tools, LLM agent orchestration (`Src/agents/agent.py`), and Streamlit UI (`Src/app.py`) are scaffolded for implementation.

---

## Project Idea & Vision

Traditional to-do apps require manual form entry for every title, description, priority, status update, or filter. **AI Task Manager** replaces that friction with an **agentic workflow**:

1. You express intent in plain English (for example: *"Add a high-priority task to finish the report by Friday"* or *"Show all pending tasks"*).
2. An AI agent interprets your intent, selects the appropriate database tool, and passes structured arguments.
3. All tasks are stored persistently in a relational database so both the AI assistant and the UI operate on a single source of truth.

---

## Core Abilities

| Capability | Description | Current Status |
| :--- | :--- | :--- |
| **Natural-Language Task Creation** | Create tasks with a title, optional description, priority (`low`, `medium`, `high`), due date, and automatic timestamp. | Partial (`create_todo` in `Src/tools/tools.py`) |
| **Task Listing & Filtering** | Query and inspect stored tasks from the database. | Stubbed (`list_todos` in `Src/tools/tools.py`) |
| **Task Updating** | Modify task status (`pending`, `in_progress`, `done`), priority, title, description, or due date. | Stubbed (`update_todos` in `Src/tools/tools.py`) |
| **Task Deletion** | Remove completed or unwanted tasks from storage. | Stubbed (`delete_todos` in `Src/tools/tools.py`) |
| **Relational Persistence** | SQLAlchemy ORM schema and session management backed by SQLite (`todos.db`), structured for future PostgreSQL migration. | Implemented (`Src/db/db.py`) |
| **Multi-Provider LLM Agent** | Tool-calling agent built with LangChain / LangGraph with dependency support for Groq, OpenAI, and Nimble integrations. | Scaffolded (`Src/agents/agent.py`) |
| **Interactive Web Interface** | Conversational and visual task management interface built with Streamlit. | Scaffolded (`Src/app.py`) |

---

## How It Works (Architecture & Main Workflow)

The project follows a **4-layer architecture** separating the presentation UI, AI reasoning, database tool execution, and ORM persistence:

```mermaid
flowchart TD
    User["User (Natural Language Input)"] --> UI["Presentation Layer (Src/app.py - Streamlit)"]
    UI --> Agent["Agent Layer (Src/agents/agent.py - LLM + LangGraph/LangChain)"]
    Agent -->|"Selects & invokes tool"| Tools["Tool Layer (Src/tools/tools.py - CRUD Tools)"]
    Tools -->|"SQLAlchemy LocalSession"| DB["Database Layer (Src/db/db.py - Todo ORM & init_db)"]
    DB --> Storage[("SQLite Database (todos.db)")]
    Storage -->|"Query / Commit Result"| DB
    DB --> Tools
    Tools -->|"Formatted Tool Response"| Agent
    Agent -->|"Natural-Language Reply"| UI
    UI --> User
```

### Main Execution Flow

1. **User Interaction (`Src/app.py`):** The Streamlit app collects chat messages or task requests from the user and renders responses and task state.
2. **Agent Reasoning (`Src/agents/agent.py`):** The LangChain/LangGraph agent loads API credentials from `.env`, decides which tool matches the user's request, and extracts structured parameters.
3. **Tool Execution (`Src/tools/tools.py`):** LangChain `@tool` functions (`create_todo`, `list_todos`, `update_todos`, `delete_todos`) run scoped CRUD operations via `LocalSession` without exposing raw SQL to the LLM.
4. **Database Persistence (`Src/db/db.py`):** SQLAlchemy maps Python `Todo` objects to the `todos` table in `todos.db`, persisting state across sessions via `init_db()` and `LocalSession`.

---

## Project Structure & Folder-by-Folder Details

```text
AI_Task_Manger_Lang_Chain/
├── .env                    # Environment variables & API keys (keep out of Git)
├── .venv/                  # Local Python 3.12 virtual environment (keep out of Git)
├── README.md               # Main project documentation (outside Src/)
├── requirements.txt        # Python package dependencies
└── Src/                    # Application source directory
    ├── app.py              # Layer 1: Streamlit UI entry point
    ├── agents/             # Layer 2: AI agent & LLM configuration
    │   └── agent.py        # Agent initialization combining LLM + CRUD tools
    ├── tools/              # Layer 3: LangChain tool definitions
    │   └── tools.py        # Database CRUD tools (Create, Read, Update, Delete)
    └── db/                 # Layer 4: Database connection & ORM schema
        └── db.py           # SQLAlchemy engine, session factory, and Todo model
```

### Detailed Breakdown by Folder & File

#### 1. Root Directory (`/`)
- **`README.md`:** Main project overview, architecture, capabilities, folder breakdown, and setup guide.
- **`requirements.txt`:** Lists project dependencies:
  - `langchain` & `langgraph` — agent framework, tool binding, and stateful workflow orchestration.
  - `langchain-groq`, `langchain-openai`, `langchain-nimble` — LLM provider integrations.
  - `streamlit` — web frontend for the task manager UI.
  - `sqlalchemy` — ORM and database toolkit.
  - `dotenv` — environment configuration support (note: `python-dotenv` provides `load_dotenv()`).
- **`.env`:** Stores sensitive configuration such as API keys (`GROQ_API_KEY`, `OPENAI_API_KEY`, etc.). Currently empty (`0` bytes) and should stay untracked.
- **`.venv/`:** Local Python virtual environment isolating project packages.

#### 2. `Src/` (Application Entry Point)
- **`Src/app.py`** *(currently empty / scaffolded)*
  - **Role:** Entry point for the Streamlit web application.
  - **Planned Responsibility:** Initialize the database (`init_db()`), render the chat and task UI, pass prompts to `Src/agents/agent.py`, and display updated tasks.

#### 3. `Src/agents/` (LLM & Orchestration Layer)
- **`Src/agents/agent.py`** *(currently empty / scaffolded)*
  - **Role:** Connects the language model to the database tools.
  - **Planned Responsibility:** Initialize the LLM using environment credentials, bind the CRUD tools from `Src/tools/tools.py`, and expose an invocation interface for `Src/app.py`.

#### 4. `Src/tools/` (LangChain CRUD Tool Layer)
- **`Src/tools/tools.py`** *(50 lines — partial implementation)*
  - **Role:** Exposes database operations as LangChain tools invoked by the agent.
  - **Defined Functions:**
    - `create_todo(title, description="", priority="medium", due_date="")` — Decorated with `@tool`. Validates priority, creates a `Todo` record with a formatted `created_at` timestamp (`%d-%m-%y %H:%M`), commits via `LocalSession`, and returns a confirmation message containing `id`, `title`, and `priority`.
    - `list_todos()` — Decorated with `@tool`; currently a `pass` stub for reading/listing tasks.
    - `update_todos()` — Placeholder stub for updating existing tasks.
    - `delete_todos()` — Placeholder stub for deleting tasks.

#### 5. `Src/db/` (Database & Schema Layer)
- **`Src/db/db.py`** *(41 lines — implemented)*
  - **Role:** Defines database connectivity, session lifecycle, and the `Todo` ORM model using SQLAlchemy `DeclarativeBase`.
  - **Key Components:**
    - `DATABASE_URL`: Set to `"sqlite:///todos.db"` (with an inline note for future PostgreSQL support).
    - `engine` & `LocalSession`: SQLAlchemy engine and `sessionmaker(bind=engine)`.
    - `init_db()`: Executes `Base.metadata.create_all(engine)` to create tables if missing.
    - `Todo` Model (`__tablename__ = "todos"`):

| Column / Attribute | Type | Default / Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `Integer` | Primary key, autoincrement | Unique task identifier |
| `title` | `String(200)` | `nullable=False` | Short task title |
| `description` | `String(500)` | `""` | Optional detailed task notes |
| `status` | `String(20)` | `"pending"` | Task state (`pending`, `in_progress`, `done`) |
| `priorty` | `String(20)` | `"medium"` | Priority level (`low`, `medium`, `high`; note attribute spelling `priorty`) |
| `due_date` | `String(20)` | `""` | Optional due date string |
| `created_at` | `String(20)` | `nullable=False` | Creation timestamp string |

  - **`Todo.to_dic()`:** Converts a `Todo` instance to a dictionary (mapping `self.priorty` to `"priority"`).

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Language** | Python 3.12 |
| **Frontend UI** | Streamlit |
| **AI & Agent Orchestration** | LangChain, LangGraph |
| **LLM Providers** | Groq (`langchain-groq`), OpenAI (`langchain-openai`), Nimble (`langchain-nimble`) |
| **Database & ORM** | SQLAlchemy + SQLite (`todos.db`) |
| **Configuration** | `.env` (`dotenv` / `python-dotenv`) |

---

## Setup & Installation

1. **Clone the repository**
   ```powershell
   git clone https://github.com/hashirahmad806/AI_Task_Manger_Lang_Chain_Pro.git
   cd AI_Task_Manger_Lang_Chain
   ```

2. **Create and activate a virtual environment (Windows PowerShell)**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Add your provider API key(s) to `.env` in the project root (for example, `GROQ_API_KEY=...` or `OPENAI_API_KEY=...`).

5. **Run the application** *(once `Src/app.py` and `Src/agents/agent.py` are implemented)*
   ```powershell
   streamlit run Src/app.py
   ```

---

## Current Roadmap & Codebase Notes

- [ ] **Complete `Src/tools/tools.py`:**
  - Fix/add missing imports (`from langchain.tools import tool` and `from datetime import datetime`) and import path (`from Src.db.db import LocalSession, Todo` or package setup).
  - Align `Todo` priority attribute naming (`priorty` in `Src/db/db.py` vs `priority` in `Src/tools/tools.py`), move `session.add/commit/refresh` inside `with LocalSession() as session:`, and check `'low'` instead of `'lower'`.
  - Implement `list_todos`, `update_todos`, and `delete_todos` (with `@tool`).
- [ ] **Implement `Src/agents/agent.py`:** Configure the LLM with `.env` keys and bind the CRUD tools.
- [ ] **Implement `Src/app.py`:** Build the Streamlit UI and call `init_db()` on startup.
- [ ] **Repository Hygiene:** Add a `.gitignore` excluding `.venv/`, `.env`, `__pycache__/`, and `*.db`.