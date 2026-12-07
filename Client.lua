-- OpenComputer Client
-- Connects to a locally hosted website to confirm it can reach the server.

local component = require("component")
local event = require("event")

if not component.isAvailable("internet") then
  error("This program requires an Internet Card component.")
end

local internet = component.internet

local serverUrl = "http://127.0.0.1:8000"
local clientId = "change-me" -- unique name per computer/user, e.g. "alice-main-base"
local pollInterval = 10 -- seconds

local function ping()
  local body = '{"client_id":"' .. clientId .. '"}'
  local headers = { ["Content-Type"] = "application/json" }
  local handle, err = internet.request(serverUrl .. "/api/ping", body, headers)
  if not handle then
    print("[ping] request failed: " .. tostring(err))
    return
  end

  while handle.read() do end -- drain response body
  local code = handle.response and handle.response() or nil
  handle.close()

  if code and code >= 200 and code < 300 then
    print("[ping] connected (HTTP " .. code .. ")")
  else
    print("[ping] server responded with HTTP " .. tostring(code))
  end
end

print("OpenComputer Client started. Server: " .. serverUrl .. " (id: " .. clientId .. ")")

while true do
  ping()
  local _, reason = event.pull(pollInterval, "interrupted")
  if reason then
    print("Shutting down.")
    break
  end
end
