# Base Management

Starting point: a single in-game OpenComputers client pings one or more
locally hosted Python websites to confirm it can connect. There is only
one `Client.lua`, but each person can host their own backend/website
locally and have the client ping it too — the client only makes
outbound requests, so it just pings every URL in its list.

## Structure

- `Client.lua` — runs on the in-game OpenComputers computer
  (requires an Internet Card). Pings each configured backend every 10 seconds.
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

Copy `Client.lua` to the OpenComputers computer and add each person's
backend address to `serverUrls` in the file (use a LAN IP if the game
and that person's backend aren't on the same machine).
