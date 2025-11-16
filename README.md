FastAPI + Celery + Redis (Dockerized)

This project is a minimal, production-ready setup for running FastAPI with Celery workers and Redis as the message broker and result backend.
Fully Dockerized and suitable for local development or deployment.

It includes:

FastAPI app (REST API)

Celery worker (background tasks)

Redis (broker + result backend)

Dockerfile + docker-compose

Example Celery tasks

Task status endpoints

Project Structure
.
├── app/
│ ├── **init**.py
│ ├── main.py
│ ├── tasks.py
│ └── celery_app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md

Tech Stack

FastAPI

Celery

Redis

Docker Compose

Uvicorn

Setup & Installation

1. Clone the project
   git clone <your-repo-url>
   cd fastapi-celery-example

2. Create .env file
   cp .env.example .env

Contents:

CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/1

Running with Docker Compose

Start all services:

docker compose up --build

Services:

Service Port Description
FastAPI 8000 API server
Celery Worker — Background task processor
Redis 6379 Queue + backend
Flower (optional) 5555 Celery monitoring UI

FastAPI docs:

http://localhost:8000/docs

FastAPI Endpoints
Root
GET /

Run a task
POST /tasks/add

Body:

{
"x": 5,
"y": 7
}

Response:

{
"task_id": "<task-id>",
"status_url": "/tasks/<task-id>"
}

Check task status
GET /tasks/{task_id}

Example output:

{
"task_id": "...",
"state": "SUCCESS",
"result": 12
}

Celery Task Example

app/tasks.py:

from time import sleep
from app.celery_app import celery

@celery.task(bind=True)
def add(self, x, y):
sleep(1)
return x + y

Celery Worker Command (docker-compose)
celery -A app.celery_app worker --loglevel=info --concurrency=1

Celery imports tasks via:

include=["app.tasks"]

Troubleshooting

1. Task not registered / "unregistered task" error

Ensure:

app/**init**.py exists

app/celery_app.py exposes both:

celery = Celery(...)
celery_app = celery

Worker command uses -A app.celery_app

2. ImportError: cannot import name 'celery_app'

The instance name didn't exist.
Fixed by adding:

celery_app = celery

3. Worker restarting repeatedly

You may have stale messages in Redis. Clear them:

docker compose exec redis redis-cli FLUSHALL

Flower (Optional)

To enable Flower monitoring UI, uncomment in docker-compose.yml:

flower:
image: mher/flower
ports: - "5555:5555"

Open:

http://localhost:5555

Useful Commands
Rebuild containers
docker compose build --no-cache

View worker logs
docker compose logs -f worker

Exec into worker container
docker compose exec celery-worker bash

Summary

This project provides a complete, clean, and Dockerized setup for:

Background task processing

Asynchronous workflows

Webhooks

Notifications

CPU-heavy jobs

Queue-based pipelines with Celery

If you want enhancements such as Postgres integration, async Celery patterns, Kubernetes manifests, or production hardening, feel free to ask.
