-- Runs automatically on every OpenOS boot.
-- Pulls the latest Client.lua from GitHub, then runs it.

local shell = require("shell")

local rawUrl = "https://raw.githubusercontent.com/danpgro/Greg-2.9-Base-Management/main/Client.lua"
local localPath = "/home/Client.lua"

print("Updating Client.lua from GitHub...")
local ok = shell.execute("wget -f " .. rawUrl .. " " .. localPath)
if not ok then
  print("Update failed, running existing cached copy if present.")
end

shell.execute(localPath)
