# app/main.py
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.celery_app import celery_app
from app.tasks import add, long_task

app = FastAPI(title="FastAPI + Celery example")

class AddRequest(BaseModel):
    x: int
    y: int

class LongRequest(BaseModel):
    seconds: int = 5

@app.get("/")
def root():
    return {"message": "FastAPI + Celery demo. POST /tasks/add or /tasks/long to start a task."}

@app.post("/tasks/add")
def run_add(req: AddRequest):
    task = add.delay(req.x, req.y)
    return {"task_id": task.id, "status_url": f"/tasks/{task.id}"}

@app.post("/tasks/long")
def run_long(req: LongRequest):
    task = long_task.delay(req.seconds)
    return {"task_id": task.id, "status_url": f"/tasks/{task.id}"}

@app.get("/tasks/{task_id}")
def get_task_status(task_id: str):
    async_result = celery_app.AsyncResult(task_id)
    response = {"task_id": task_id, "state": async_result.state}
    # include info if available
    info = async_result.info
    if info is not None:
        response["info"] = info
    # when finished, include result
    if async_result.state == "SUCCESS":
        response["result"] = async_result.result
    elif async_result.state == "FAILURE":
        response["error"] = str(async_result.result)
    return response
