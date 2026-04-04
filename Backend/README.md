# Task Manager API

FastAPI backend with **MongoDB** (persistent data) and **Redis** (task list cache). Users sign up and log in; passwords are stored as **bcrypt** hashes. Protected routes use **JWT** (`Authorization: Bearer <token>`).

## Stack

| Piece | Role |
|--------|------|
| FastAPI | REST API |
| Uvicorn | ASGI server |
| MongoDB | `users` and `tasks` collections |
| Redis | Caches `GET /tasks` (TTL 300s); cache invalidated on new task |
| passlib + bcrypt | Password hashing |
| python-jose | JWT access tokens |

## Prerequisites

- Python 3.10+ (project uses 3.14-compatible deps)
- [MongoDB](https://www.mongodb.com/) running locally (default `mongodb://localhost:27017/`)
- [Redis](https://redis.io/) running locally (default `localhost:6379`)

## Project layout

```
Task-manager
├── app
│   ├── main.py       # FastAPI app, router mount
│   ├── database.py   # MongoDB client & collections
│   ├── model.py      # Pydantic models (Task, User)
│   ├── auth.py       # JWT, bcrypt, Bearer token dependency
│   ├── routes.py     # API routes
│   └── redis.py      # Redis client
├── requirement.txt
└── README.md
```

## Setup

```bash
python -m venv .env
# Windows
.\.env\Scripts\activate
# Linux / macOS
# source .env/bin/activate

pip install -r requirement.txt
```

`bcrypt` is pinned to `<4.1` for compatibility with passlib’s bcrypt backend.

## Run

```bash
uvicorn app.main:app --reload
```

API: `http://127.0.0.1:8000`  
Interactive docs: `http://127.0.0.1:8000/docs`

## API overview

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/` | No | Health / welcome message |
| POST | `/signup` | No | Register with `email`, `password` (JSON body) |
| POST | `/login` | No | Returns `{ "access_token": "<JWT>" }` |
| POST | `/task` | **Yes** — Bearer JWT | Create a task (`title`, `description`, `completed` optional) |
| GET | `/tasks` | No | List tasks (Redis cache when available) |

### Auth flow

1. **Signup** — `POST /signup` with `{"email": "...", "password": "..."}`.
2. **Login** — `POST /login` with same shape; copy `access_token`.
3. **Protected calls** — e.g. `POST /task` with header:

   `Authorization: Bearer <access_token>`

In Swagger UI (`/docs`), use **Authorize** and paste the token (without the `Bearer ` prefix if the UI adds it automatically—follow the UI hint).

## Configuration notes

- Mongo URI and DB name are set in `app/database.py` (`task_manager` database).
- JWT secret and algorithm are in `app/auth.py` — **use environment variables in production**, not hard-coded secrets.
- Redis connection settings are in `app/redis.py`.
