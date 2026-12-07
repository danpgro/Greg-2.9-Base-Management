"""
Minimal backend: lets OpenComputer clients check in, and the website
shows which clients are currently connected.

Run with:
    uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from __future__ import annotations

import threading
import time

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(title="Base Management Backend")

_lock = threading.Lock()
_last_ping: dict[str, float] = {}  # client_id -> last ping time


class Ping(BaseModel):
    client_id: str


@app.post("/api/ping")
def ping(payload: Ping) -> dict[str, str]:
    """Called by an OpenComputer client to confirm it can reach the server."""
    with _lock:
        _last_ping[payload.client_id] = time.time()
    return {"status": "ok"}


@app.get("/api/status")
def get_status() -> dict[str, dict[str, bool | float]]:
    """Called by the website to check which clients have recently pinged in."""
    now = time.time()
    with _lock:
        return {
            client_id: {"connected": (now - last) < 30, "last_ping": last}
            for client_id, last in _last_ping.items()
        }


app.mount("/", StaticFiles(directory="static", html=True), name="static")
