-- OpenComputer Client
-- Connects to one or more locally hosted websites to confirm it can reach them.

local component = require("component")
local event = require("event")

if not component.isAvailable("internet") then
  error("This program requires an Internet Card component.")
end

local internet = component.internet

-- One entry per person's publicly reachable backend (e.g. an ngrok/Cloudflare Tunnel URL).
local serverUrls = {
  "https://rephrase-regulate-showroom.ngrok-free.dev",
}
local pollInterval = 10 -- seconds

local function ping(serverUrl)
  local handle, err = internet.request(serverUrl .. "/api/ping", "")
  if not handle then
    print("[ping] " .. serverUrl .. " request failed: " .. tostring(err))
    return
  end

  -- handle.read() raises an error (e.g. "connection refused") instead of returning nil on failure
  local ok, readErr = pcall(function()
    while handle.read() do end
  end)

  local code, codeErr = nil, nil
  if handle.response then
    code, codeErr = handle.response()
  end
  handle.close()

  if not ok then
    print("[ping] " .. serverUrl .. " connection error: " .. tostring(readErr))
  elseif code and code >= 200 and code < 300 then
    print("[ping] " .. serverUrl .. " connected (HTTP " .. code .. ")")
  else
    print("[ping] " .. serverUrl .. " responded with HTTP " .. tostring(code) .. " (" .. tostring(codeErr) .. ")")
  end
end

print("OpenComputer Client started. Servers: " .. table.concat(serverUrls, ", "))

while true do
  for _, serverUrl in ipairs(serverUrls) do
    ping(serverUrl)
  end
  local _, reason = event.pull(pollInterval, "interrupted")
  if reason then
    print("Shutting down.")
    break
  end
end
