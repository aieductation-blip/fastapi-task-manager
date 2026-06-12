# ARCHITECTURE.md

## Overview

`fastapi-task-manager` is a RESTful web API designed to manage user tasks with secure JWT-based authentication. It adheres to a layered architecture pattern, segregating API routes, business logic services, and data models. The system relies on FastAPI for web handling, PostgreSQL for persistent storage, and JWT tokens for user authentication, ensuring a modular, scalable, and secure design.

## Tech Stack
- **FastAPI**: Chosen over Flask for native async support and built-in data validation with Pydantic, enabling high-performance, asynchronous request handling.
- **PostgreSQL**: Rationale for selection includes compliance with SQL standards, robust support for complex queries, and mature tooling. Chosen over MySQL for advanced JSONB features beneficial for task metadata.
- **JWT**: Used for stateless authentication to simplify session management compared to server-side sessions, allowing distributed deployment.

## Architecture Diagram

+------------------+          +-------------------+          +------------------+
|   API Layer      |          |  Service Layer    |          | Data Models &   |
|  (routes.py)     |<-------->| (service.py)      |<-------->| DB Access (models.py)|
|  - /tasks        |   HTTP   | - business logic  |   ORM    | and schemas     |
|  - /users        |          |   functions       |          | (Pydantic, SQLAlchemy)|
+------------------+          +-------------------+          +------------------+
        |                                       
        v                                     
  +---------------+                                  
  |  FastAPI App  |                       
  |  (main.py)    |                       
  +---------------+                       
        |                                     
        v                                     
+------------------------------+                                 
| PostgreSQL Database        |                                  
|  - users (id, username, password_hash) |         
|  - tasks (id, user_id, title, description, status, created_at, updated_at) |   
+------------------------------+                                 

## Component Breakdown

### API Layer (`routes.py`)

- **Responsibilities**: Defines HTTP endpoints, handles request validation, JWT authentication, and delegates to service functions.
- **Endpoints**:
  - `POST /register` (create new user, expects `username`, `password`)
  - `POST /login` (authenticate user, returns JWT token)
  - `GET /tasks/` (list user's tasks, requires JWT)
  - `POST /tasks/` (create new task)
  - `PUT /tasks/{task_id}` (update task)
  - `DELETE /tasks/{task_id}` (delete task)
- **Example Request**:
  - `POST /login` with JSON body `{"username": "alice", "password": "secret"}`
  - Response includes JWT token in JSON: `{"access_token": "eyJhbGciOiJIUzI1Ni..."}`

### Service Layer (`service.py`)

- **Responsibilities**: Encapsulates business logic, such as user authentication, task CRUD operations, permission checks.
- **Why this layer**: Separates raw data access from validation and logic, facilitating testing and future scalability.
- **Example Operations**:
  - `authenticate_user(username, password)` returns user object if credentials valid.
  - `create_task(user_id, task_data)` inserts into `tasks`.
  - `get_user_tasks(user_id)` retrieves all tasks for specified user.
- **Implementation detail**: Uses async functions, e.g., `async def get_user_tasks(user_id):`

### Data Models & ORM (`models.py`, `schemas.py`)

- **Data Access (models.py)**: Uses SQLAlchemy ORM with async support (`asyncpg` driver over PostgreSQL).
- **Key Tables & Columns**:
  - `users`: `id`, `username`, `password_hash`
  - `tasks`: `id`, `user_id`, `title`, `description`, `status`, `created_at`, `updated_at`
- **Schemas (`schemas.py`)**: Pydantic models to validate request payloads and responses.

## Data Flow & Protocols

1. **User Registration / Login**:
   - POST `/register`: Input JSON `{"username": "alice", "password": "secret"}`.
   - Creates new `users` record, hashes password using bcrypt.
   - POST `/login`: Input same JSON; upon validation, generates JWT with secret from environment variable.
   - Response: `{"access_token": "<JWT>"}`.

2. **Task Management**:
   - **Create Task**:
     - POST `/tasks/` with payload:
       ```json
       {
         "title": "Complete report",
         "description": "Finish the quarterly report",
         "status": "pending"
       }
       ```
     - Authentication via `Authorization: Bearer <JWT>`.
     - Service inserts into `tasks` table.  
   - **Get Tasks**:
     - GET `/tasks/` with JWT.
     - Service queries `tasks` where `user_id` matches authenticated user.
   - **Update/Delete Task**:
     - PUT `/tasks/{task_id}` or DELETE `/tasks/{task_id}`.
     - Validates ownership before proceeding.

## Environment & Configuration

- All secrets and configs (DB URL, JWT secret, etc.) are loaded via environment variables:
  - `DATABASE_URL`: PostgreSQL connection string.
  - `JWT_SECRET`: Secret key for signing JWT tokens.
  - `JWT_ALGORITHM`: Algorithm for tokens, e.g., `HS256`.

## Development & CLI Commands (`Makefile`)

- `make dev`: run development server (`uvicorn main:app --reload`)
- `make test`: execute pytest tests.
- `make db-migrate`: apply Alembic migrations to PostgreSQL.
- `make seed`: seed initial data if needed.

## Testing Strategy

- Use `pytest` with async support (`pytest-asyncio`) for testing endpoints and services.
- Mocks to be used for database interactions to isolate tests.
- End-to-end tests cover login, JWT validation, task CRUD.

## Documentation & README

- Includes API endpoint descriptions, authentication flow, environment setup instructions, and contributing guidelines.
- Docstrings extensively used within route handlers and services for inline documentation.

---

This complete architecture ensures modularity, security, and performance suitable for production deployment with FastAPI, PostgreSQL, and JWT.