-- OpenComputer Client
-- Connects to one or more locally hosted websites to confirm it can reach them.

local component = require("component")
local event = require("event")

if not component.isAvailable("internet") then
  error("This program requires an Internet Card component.")
end

local internet = component.internet

-- One entry per person's locally hosted backend.
local serverUrls = {
  "http://127.0.0.1:8000",
}
local pollInterval = 10 -- seconds

local function ping(serverUrl)
  local handle, err = internet.request(serverUrl .. "/api/ping", "")
  if not handle then
    print("[ping] " .. serverUrl .. " request failed: " .. tostring(err))
    return
  end

  while handle.read() do end -- drain response body
  local code = handle.response and handle.response() or nil
  handle.close()

  if code and code >= 200 and code < 300 then
    print("[ping] " .. serverUrl .. " connected (HTTP " .. code .. ")")
  else
    print("[ping] " .. serverUrl .. " responded with HTTP " .. tostring(code))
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
