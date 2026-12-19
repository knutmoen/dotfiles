-- ============================================================================
-- Hammerspoon init.lua
--
-- Purpose:
--   Deterministic application switching via hotkeys.
--
-- Behavior:
--   - If app is running: focus its main window
--   - If not running: launch and focus
--
-- Configuration:
--   - Apps are defined declaratively in ~/.apps.json
--
-- Non-goals:
--   - Window layouts
--   - Spaces management
--   - UI / notifications
-- ============================================================================

local LAUNCH_DELAY    = 1.0
local HERDR_CMD_DELAY = LAUNCH_DELAY + 0.5

-- ---------------------------------------------------------------------------
-- Hyper key (system layer)
-- ---------------------------------------------------------------------------

local HYPER = { "ctrl", "alt", "cmd", "shift" }

-- ---------------------------------------------------------------------------
-- Load app configuration
-- ---------------------------------------------------------------------------

local appsFile = hs.configdir .. "/apps.json"
local apps = hs.json.read(appsFile)

if not apps then
  hs.alert.show("Failed to load ~/.apps.json")
  return
end

-- ---------------------------------------------------------------------------
-- Core behavior
-- ---------------------------------------------------------------------------

local function focusOrLaunch(appName, processName)
  local app = hs.application.find(processName)

  -- App not running → launch
  if not app then
    hs.application.launchOrFocus(appName)

    hs.timer.doAfter(LAUNCH_DELAY, function()
      local launched = hs.application.find(processName)
      if launched and launched:mainWindow() then
        launched:mainWindow():focus()
      end
    end)

    return
  end

  -- App running → focus main window
  local window = app:mainWindow()
  if window then
    window:focus()
  else
    hs.application.launchOrFocus(appName)
  end
end

-- ---------------------------------------------------------------------------
-- Herdr launcher
-- ---------------------------------------------------------------------------

local function herdrCommand()
  for _, path in ipairs({ "/opt/homebrew/bin/herdr", "/usr/local/bin/herdr" }) do
    if hs.fs.attributes(path) then
      return path
    end
  end

  local path, ok = hs.execute("command -v herdr", false)
  if ok then
    return path:gsub("%s+$", "")
  end

  return nil
end

local function herdrIfAvailable()
  local command = herdrCommand()
  if not command then
    hs.alert.show("Herdr er ikke installert")
    return
  end

  local front = hs.application.frontmostApplication()
  if not front or front:name() ~= "Ghostty" then
    return
  end

  local script = [[
    tell application "Ghostty"
      if not (exists front window) then return
      set term to focused terminal of selected tab of front window
      input text "]] .. command .. [[\n" to term
    end tell
  ]]
  local okScript = hs.osascript.applescript(script)
  if not okScript then
    hs.alert.show("Kunne ikke starte Herdr i Ghostty. Sjekk Automation-tillatelsen for Hammerspoon.")
  end
end

local function openHerdr()
  focusOrLaunch("Ghostty", "Ghostty")

  hs.timer.doAfter(HERDR_CMD_DELAY, function()
    herdrIfAvailable()
  end)
end

-- ---------------------------------------------------------------------------
-- Hotkey bindings (Hyper + letter from apps.json)
-- ---------------------------------------------------------------------------

for _, app in pairs(apps) do
  local hotkey = app.hotkey
  if hotkey and #hotkey >= 2 then
    local key = hotkey[#hotkey]

    hs.hotkey.bind(HYPER, key, function()
      focusOrLaunch(app.app, app.process)
    end)
  end
end

hs.hotkey.bind(HYPER, "T", openHerdr)

-- ---------------------------------------------------------------------------
-- Reload configuration (system-level)
-- ---------------------------------------------------------------------------

hs.hotkey.bind(HYPER, "R", function()
  hs.reload()
  hs.alert.show("Hammerspoon reloaded")
end)
