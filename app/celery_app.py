# app/celery_app.py
import os
from celery import Celery

BROKER = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0")
BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/1")

# create the Celery instance (common name `celery`)
celery = Celery(
    "fastapi_celery_app",
    broker=BROKER,
    backend=BACKEND,
    include=["app.tasks"],  # ensure worker imports tasks module on start
)

# Backwards-compatible alias: some modules import `celery_app`
celery_app = celery

# recommended simple config
celery.conf.update(
    result_expires=3600,
    task_track_started=True,
)
