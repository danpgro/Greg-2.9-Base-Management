const statusEl = document.getElementById("status");

async function refreshStatus() {
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    const clients = Object.keys(data);
    if (clients.length === 0) {
      statusEl.textContent = "No clients have checked in yet";
      return;
    }
    statusEl.textContent = clients
      .map((id) => `${id}: ${data[id].connected ? "connected" : "not connected"}`)
      .join("\n");
  } catch (err) {
    statusEl.textContent = "Failed to reach backend: " + err;
  }
}

refreshStatus();
setInterval(refreshStatus, 5000);
