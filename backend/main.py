"""
Minimal backend: lets the OpenComputer client check in, and the website
shows whether it's connected.

Run with:
    uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from __future__ import annotations

import time

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Base Management Backend")

_last_ping: float | None = None


@app.post("/api/ping")
def ping() -> dict[str, str]:
    """Called by the OpenComputer client to confirm it can reach the server."""
    global _last_ping
    _last_ping = time.time()
    return {"status": "ok"}


@app.get("/api/status")
def get_status() -> dict[str, bool | float | None]:
    """Called by the website to check if the client has recently pinged in."""
    connected = _last_ping is not None and (time.time() - _last_ping) < 30
    return {"connected": connected, "last_ping": _last_ping}


app.mount("/", StaticFiles(directory="static", html=True), name="static")
