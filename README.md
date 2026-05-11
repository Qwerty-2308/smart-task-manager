# Smart Task Manager

A Flask-based task management web application with real-time WebSocket updates, PostgreSQL storage, and Pandas/NumPy analytics.

## Features

- **Authentication** — Register, login, logout with hashed passwords
- **Task CRUD REST API** — Add, update, delete, list tasks (title, description, priority, status, created date)
- **PostgreSQL** — Persistent storage for users and tasks
- **Analytics** — Live stats (total, completed, pending, completion %) powered by Pandas & NumPy
- **WebSockets** — Real-time task updates via Flask-SocketIO (no page reload needed)
- **Responsive UI** — Clean dark-theme dashboard with sidebar, filters, and edit modal

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11+, Flask 3 |
| Database | PostgreSQL + SQLAlchemy |
| Real-time | Flask-SocketIO + eventlet |
| Analytics | Pandas, NumPy |
| Frontend | HTML, CSS, vanilla JS, Socket.IO client |

## Project Structure

```
smart-task-manager/
├── app/
│   ├── __init__.py       # App factory, extensions
│   ├── models.py         # SQLAlchemy models (User, Task)
│   ├── auth.py           # Register / login / logout routes
│   ├── tasks.py          # Task CRUD REST API
│   ├── analytics.py      # Pandas/NumPy analytics endpoint
│   ├── sockets.py        # WebSocket event handlers
│   └── templates/
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       └── index.html
├── static/
│   └── style.css
├── config.py
├── run.py
├── schema.sql
├── requirements.txt
└── .env.example
```

## Setup

### 1. Prerequisites

- Python 3.11+
- PostgreSQL running locally

### 2. Install dependencies

```bash
cd smart-task-manager
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Create the database

```bash
createdb task_manager
```

### 4. Configure environment

```bash
cp .env.example .env
# Edit .env:
#   SECRET_KEY=your-secret-key
#   DATABASE_URL=postgresql://user:password@localhost/task_manager
```

### 5. Run

```bash
python run.py
```

Open [http://localhost:5000](http://localhost:5000) — tables are created automatically on first run.

## REST API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks` | Get all tasks for logged-in user |
| POST | `/api/tasks` | Create a task |
| PUT | `/api/tasks/<id>` | Update a task |
| DELETE | `/api/tasks/<id>` | Delete a task |
| GET | `/api/analytics` | Pandas/NumPy analytics summary |

### Task JSON payload

```json
{
  "title": "Write unit tests",
  "description": "Cover auth and task endpoints",
  "priority": "high"
}
```

`priority`: `low` | `medium` | `high`  
`status` (update only): `pending` | `in_progress` | `completed`

## WebSocket Events (server → client)

| Event | Payload |
|-------|---------|
| `task_added` | full task object |
| `task_updated` | full task object |
| `task_deleted` | `{ "id": 42 }` |

## Database Schema

See [`schema.sql`](schema.sql) for the raw PostgreSQL DDL.
