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

Each collaborator can run their own backend and website. Install Python 3 and
Git, then clone the repository and start the backend in PowerShell:

```powershell
git clone https://github.com/danpgro/Greg-2.9-Base-Management.git
cd Greg-2.9-Base-Management/backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Keep the terminal running and open http://127.0.0.1:8000 on your computer.
The website shows whether the in-game client has recently pinged this backend.

## Make the backend reachable

The in-game computer sends requests from the Minecraft server, so a backend on
another person's computer needs a publicly reachable URL. For example, use
ngrok:

1. Install ngrok using its [download instructions](https://ngrok.com/download)
   and create or sign in to an ngrok account.
2. Follow the dashboard instructions to configure your authtoken locally. Keep
   the token private and do not commit it to Git.
3. Find or create your static domain in the ngrok dashboard. In a separate
   terminal, start a tunnel to your backend:

   ```powershell
   ngrok http --url=YOUR-DOMAIN.ngrok-free.dev 8000
   ```

   Replace the example hostname with your actual domain and suffix. Confirm
   ngrok reports `Session Status: online`, and keep both terminals running.
4. Give your HTTPS URL to the person managing the in-game client.

With a remote Minecraft server, `127.0.0.1` refers to that server, not your
computer. The server's OpenComputers network rules may also block LAN IPs.

**Security:** The tunnel exposes the backend and website publicly. There is
currently no authentication, so anyone who can reach the URL can send a ping
and make the website show a connected status. Use this setup for testing only.

## Link the in-game client

There is one shared OpenComputers client. Add each collaborator's public URL
to the `serverUrls` table in `Client.lua`, preserving the existing entries:

```lua
local serverUrls = {
  "https://first-domain.ngrok-free.dev",
  "https://second-domain.ngrok-free.dev",
}
```

Replace the example hostnames with the actual URLs. Commit and push the client
change to `main` for the shared computer to download it. URLs committed to this
public repository are visible to everyone.

The computer needs OpenOS, an Internet Card, and permission to make outbound
HTTPS requests. To install automatic startup once, run this in OpenOS:

```text
wget -f https://raw.githubusercontent.com/danpgro/Greg-2.9-Base-Management/main/autorun.lua /autorun.lua
```

Reboot the computer. Autorun downloads `Client.lua` from GitHub into
`/home/Client.lua` and runs it. Reboot after pushing changes; local edits to
`/home/Client.lua` will be overwritten by the next successful download.

## Verify the link

- The in-game computer should report `connected (HTTP 200)` for your URL, and
  your local website should show the client as connected.
- Open http://127.0.0.1:4040 on your computer to inspect ngrok requests. The
  client sends `POST /api/ping`; opening that path in a browser sends a GET and
  is not a valid ping test.
- If it does not connect, check that the backend and ngrok are running, the URL
  is correct, and the Minecraft server permits outbound HTTPS. The website
  shows disconnected after 30 seconds without a ping.
