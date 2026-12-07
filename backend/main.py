"""
Backend API for the GTNH base management project.

Receives status reports from the in-game OpenComputer client and lets the
website front end view status and queue commands for the client to execute.

Run with:
    uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from __future__ import annotations

import itertools
import threading
import time
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(title="Base Management Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

_lock = threading.Lock()
_latest_status: dict[str, Any] = {}
_command_queue: list[dict[str, Any]] = []
_command_results: dict[int, dict[str, Any]] = {}
_id_counter = itertools.count(1)


class StatusReport(BaseModel):
    timestamp: int | None = None
    online: bool | None = None

    class Config:
        extra = "allow"


class CommandRequest(BaseModel):
    action: str
    args: dict[str, Any] = {}


class CommandResult(BaseModel):
    id: int
    result: dict[str, Any]


@app.post("/api/report")
def post_report(report: StatusReport) -> dict[str, str]:
    """Called by the OpenComputer client to report its current status."""
    with _lock:
        _latest_status.clear()
        _latest_status.update(report.model_dump())
        _latest_status["received_at"] = time.time()
    return {"status": "ok"}


@app.get("/api/status")
def get_status() -> dict[str, Any]:
    """Called by the website to display the latest reported status."""
    with _lock:
        return dict(_latest_status)


@app.get("/api/commands")
def get_commands() -> list[dict[str, Any]]:
    """Called by the OpenComputer client to fetch and clear pending commands."""
    with _lock:
        pending = list(_command_queue)
        _command_queue.clear()
    return pending


@app.post("/api/commands")
def queue_command(command: CommandRequest) -> dict[str, Any]:
    """Called by the website to queue a command for the client to run."""
    command_id = next(_id_counter)
    with _lock:
        _command_queue.append({"id": command_id, "action": command.action, "args": command.args})
    return {"id": command_id, "status": "queued"}


@app.post("/api/commands/result")
def post_command_result(payload: CommandResult) -> dict[str, str]:
    """Called by the OpenComputer client to report the result of a command."""
    with _lock:
        _command_results[payload.id] = payload.result
    return {"status": "ok"}


@app.get("/api/commands/result/{command_id}")
def get_command_result(command_id: int) -> dict[str, Any]:
    with _lock:
        return _command_results.get(command_id, {"status": "pending"})


app.mount("/", StaticFiles(directory="static", html=True), name="static")
