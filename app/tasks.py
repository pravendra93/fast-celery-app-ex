# app/tasks.py
from time import sleep
from app.celery_app import celery_app

@celery_app.task(bind=True)
def add(self, x, y):
    # example "long" task
    sleep(3)
    return x + y

@celery_app.task(bind=True)
def long_task(self, seconds: int = 5):
    # emulate work and report progress
    for i in range(seconds):
        sleep(1)
        # optionally set meta info (requires result backend)
        self.update_state(state="PROGRESS", meta={"progress": int((i+1)/seconds*100)})
    return {"status": "done", "worked_seconds": seconds}
