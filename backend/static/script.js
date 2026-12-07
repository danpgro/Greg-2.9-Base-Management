const statusEl = document.getElementById("status");

async function refreshStatus() {
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    statusEl.textContent = data.connected ? "Client connected" : "Client not connected";
  } catch (err) {
    statusEl.textContent = "Failed to reach backend: " + err;
  }
}

refreshStatus();
setInterval(refreshStatus, 5000);
