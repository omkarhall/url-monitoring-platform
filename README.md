# Distributed URL Monitoring Platform

A full-stack monitoring platform for tracking website and API health using a React dashboard, FastAPI backend, PostgreSQL, Redis, Celery workers, Celery Beat, and Docker Compose.

This project allows users to create monitoring targets, trigger manual health checks, run scheduled checks automatically, store check history, and track incidents when monitored services fail.

---

## Features

- Create and manage website/API monitoring targets
- Trigger manual health checks from the dashboard
- Run scheduled checks automatically using Celery Beat
- Store persistent check history in PostgreSQL
- Track incidents when checks fail and resolve them on recovery
- Queue background monitoring jobs through Redis and Celery
- View targets, latest status, last checked time, check history, and incidents in a React frontend
- Run the full stack locally with Docker Compose

---

## Architecture

The system is split into multiple services:

- **React frontend** for the monitoring dashboard
- **FastAPI backend** for APIs and business logic
- **PostgreSQL** for persistent storage
- **Redis** as the Celery broker/backend
- **Celery worker** for asynchronous check execution
- **Celery Beat** for periodic scheduling

```md
![Architecture Diagram](./screenshots/architecture-diagram.png)
```

### High-level flow

1. A user creates a target from the React dashboard
2. The frontend sends the request to the FastAPI backend
3. The backend stores the target in PostgreSQL
4. A manual check or scheduler queues a monitoring task
5. Redis holds the queued task
6. A Celery worker consumes the task and performs the HTTP check
7. The worker stores the result in PostgreSQL
8. Incident state is updated based on success/failure
9. The frontend fetches and displays target status, check history, and incidents

---

## Tech Stack

### Frontend
- React
- Vite
- Axios
- React Router

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- HTTPX

### Background Processing
- Celery
- Redis

### Database / Infrastructure
- PostgreSQL
- Docker
- Docker Compose

---

## Project Structure

```text
url-monitoring-platform/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── tasks/
│   │   └── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
├── screenshots/
├── .gitignore
└── README.md
```

---

## Services

When started with Docker Compose, the system runs the following services:

- **frontend** — React/Vite dashboard
- **api** — FastAPI backend
- **worker** — Celery worker for asynchronous checks
- **beat** — Celery Beat scheduler for recurring checks
- **postgres** — PostgreSQL database
- **redis** — Redis broker/backend for Celery

---

## Running the Project

### Prerequisites

Make sure you have installed:

- Docker Desktop
- Git

That is enough if you are running everything through Docker Compose.

---

## Start the Full Stack

From the project root, run:

```bash
docker compose up --build
```

This starts:

- PostgreSQL
- Redis
- FastAPI API
- Celery worker
- Celery Beat
- React frontend

### URLs

Frontend:

```text
http://127.0.0.1:5173
```

Backend API:

```text
http://127.0.0.1:8000
```

Swagger docs:

```text
http://127.0.0.1:8000/docs
```

---

## Stopping the Stack

To stop all containers:

```bash
docker compose down
```

To stop all containers **and clear persisted Postgres data**:

```bash
docker compose down -v
```

Use `-v` only when you want a full reset of database state.

---

## Common Docker Commands

### Start everything
```bash
docker compose up --build
```

### Start in background
```bash
docker compose up --build -d
```

### Stop everything
```bash
docker compose down
```

### Stop and remove volumes
```bash
docker compose down -v
```

### View logs for all services
```bash
docker compose logs
```

### View logs for one service
```bash
docker compose logs api
docker compose logs worker
docker compose logs beat
docker compose logs frontend
```

---

## Main API Endpoints

### Targets
- `GET /targets/` — list all targets
- `POST /targets/` — create a target
- `GET /targets/{id}` — get one target

### Checks
- `POST /targets/{id}/check-now` — queue a manual check
- `GET /targets/{id}/checks` — get check history
- `GET /tasks/{task_id}` — get Celery task status (if enabled in your backend)

### Incidents
- `GET /targets/{id}/incidents` — get incident history

---

## Example Workflow

1. Open the frontend dashboard
2. Create a target such as `https://www.google.com`
3. Click **Run Check**
4. The backend queues the task in Redis
5. The Celery worker executes the check asynchronously
6. The check result is stored in PostgreSQL
7. If the check fails, an incident is opened
8. If a later check succeeds, the incident is resolved
9. The dashboard can be refreshed to view updated status and history

---

## Reliability Features

- Asynchronous task execution through Celery
- Scheduled checks with Celery Beat
- Incident tracking for failures and recovery
- Retry support for transient request/network errors
- Logging for worker execution and scheduler behavior
- Persistent database-backed history for checks and incidents

---

## Frontend Features

- Dashboard for viewing all monitoring targets
- Form for creating new targets
- Latest health status shown per target
- Last checked time shown per target
- Target details page with:
  - target configuration
  - check history
  - incident history
- Inline success/error feedback
- Manual refresh support on detail page

---

## Future Improvements

- add charts for uptime and latency trends
- support custom headers and request bodies
- add worker heartbeat tracking
- add notifications for incidents
- add authentication and user accounts
- add automated tests
- replace `create_all()` with proper database migrations
- improve dashboard polling or live updates

---

## License

This project is for educational and portfolio purposes.
