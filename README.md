# Base Management

Starting point: an in-game OpenComputers client pings a locally hosted
Python website to confirm it can connect. Everything else (status
reporting, commands, etc.) will be built on top of this once the
connection works.

## Structure

- `Client.lua` — runs on the in-game OpenComputers computer
  (requires an Internet Card). Pings the backend every 10 seconds.
- `backend/` — FastAPI server + static website.
  - `main.py` — `/api/ping` (client calls this) and `/api/status` (website calls this).
  - `static/` — website front end showing whether the client is connected.

## Running the backend

```powershell
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Then open http://127.0.0.1:8000 in a browser.

## In-game client

Copy `Client.lua` to the OpenComputers computer and update
`serverUrl` in the file to point at the machine running the backend
(use its LAN IP if the game and server aren't on the same machine).
