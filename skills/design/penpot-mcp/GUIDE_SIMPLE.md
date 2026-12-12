# Penpot Direct CLI — simple guide

This skill drives Penpot from Python **without an MCP server**.

## Actual architecture

```text
Python command
  → local socket 127.0.0.1:4404
  → Python WebSocket bridge 127.0.0.1:4402
  → Penpot Direct Bridge plugin in the browser
  → Penpot Plugin API
  → design open in Penpot
```

Why the plugin is still required: Penpot has no public REST API to edit the canvas directly. The browser plugin is the context allowed to read and modify the design. The MCP server is not used.

With `connect`, the "browser" is a headless Chromium (Playwright) started by the skill itself, so no manual step is needed.

## Main files

- `scripts/cli.py` — user commands.
- `scripts/direct_bridge.py` — WebSocket bridge and local server.
- `scripts/skill_env.py` — `PenpotSkillEnv`: reads the skill `.env` (`PENPOT_URL`, `PENPOT_EMAIL`, `PENPOT_PASSWORD`, optional `PENPOT_TEAM`, `PENPOT_PLUGIN_PORT`).
- `scripts/penpot_session.py` — `PenpotApi` (RPC login, list/find/create files) and `PenpotSession` (headless Playwright: opens the file, installs/opens the plugin, clicks Connect).
- `scripts/ds-helpers.js` — verified JavaScript helpers to prepend to `execute` build scripts.
- `plugin/` — the compiled Penpot plugin, loaded in the browser.
- `how-to/` — task guides: `connect.md`, `avoid-pitfalls.md`, `write-plugin-code.md`, `design-screens.md`, `audit-design-system.md`, `design-to-code.md`, `prototype.md`.

## What `serve` does

`serve` starts three things:

- `http://127.0.0.1:4400/manifest.json` — serves the Penpot plugin (port set by `PENPOT_PLUGIN_PORT`).
- `ws://127.0.0.1:4402` — receives the plugin connection.
- `127.0.0.1:4404` — receives CLI commands, localhost only.

Control stays local so that no machine on the network can run JavaScript in your design.

## Exact protocol

### 1. The CLI sends to the Python bridge

```json
{
  "action": "execute",
  "code": "return penpotUtils.getPages();",
  "timeout": 60
}
```

### 2. The Python bridge sends to the plugin

```json
{
  "id": "task-uuid",
  "task": "executeCode",
  "params": {
    "code": "return penpotUtils.getPages();"
  }
}
```

### 3. The plugin replies

```json
{
  "id": "task-uuid",
  "success": true,
  "data": {
    "result": ["..."],
    "log": ""
  }
}
```

The bridge matches the reply to the task by its `id`, then returns it to the CLI.

## Commands

### Start the bridge (your own browser)

```bash
python scripts/cli.py serve
```

### List files (uses the `.env` login)

```bash
python scripts/cli.py files
```

### Connect headlessly

```bash
python scripts/cli.py connect --file "<name or id>"
python scripts/cli.py connect --new "<name>"
```

Logs in with the `.env` credentials, starts the bridge if needed, opens the file in headless Chromium, installs/opens the plugin, clicks **Connect**, prints `{"connected": true, ...}` and keeps running until Ctrl+C / SIGTERM. `--new` creates a file (confirm with the user first).

### Screenshot the canvas

```bash
python scripts/cli.py screenshot --output /absolute/path/canvas.png
```

Asks the running `connect` session to save a PNG of the whole canvas. Fails if no `connect` session is running.

### Check the connection

```bash
python scripts/cli.py status
```

Expected result when the plugin is connected:

```json
{
  "plugin_connected": true,
  "transport": "direct-websocket-python",
  "mcp_required": false
}
```

### Read the Penpot documentation

```bash
python scripts/cli.py overview
python scripts/cli.py api-types
python scripts/cli.py api-info Board
python scripts/cli.py api-info Board addFlexLayout
```

### Run JavaScript in Penpot

```bash
python scripts/cli.py execute --code 'return penpotUtils.getPages();'
python scripts/cli.py execute --code 'return penpotUtils.shapeStructure(penpot.root, 3);'
python scripts/cli.py execute --code 'return penpotUtils.tokenOverview();'
```

### Export a shape or board

```bash
python scripts/cli.py export selection --format png --output /absolute/path/image.png
```

The path must be absolute. An existing file is not replaced without `--force`.

### Import an image

```bash
python scripts/cli.py import /absolute/path/logo.png --x 100 --y 100 --width 400
```

Accepted formats: JPEG, PNG, GIF, WebP.

## Quick start

1. Fill `PENPOT_URL`, `PENPOT_EMAIL`, `PENPOT_PASSWORD` in `$CURRENT_SKILL_DIRECTORY/.env` (template `.env.example`).
2. `python scripts/cli.py files` to find the file.
3. `python scripts/cli.py connect --file "<name or id>"` (keep it running in the background).
4. `python scripts/cli.py status` → `plugin_connected` is `true`.
5. Start with read-only calls:

```bash
python scripts/cli.py execute --code 'return penpotUtils.getPages();'
python scripts/cli.py execute --code 'return penpotUtils.shapeStructure(penpot.root, 3);'
```

Manual alternative (your own browser): run `serve`, then in Penpot **Plugins → Load from URL**, load `http://127.0.0.1:4400/manifest.json`, and click **Connect to Python bridge**.

See `how-to/connect.md` for pitfalls.

## If Penpot is open on another computer

Do not expose ports 4400/4402/4404 to the network. Use an SSH tunnel:

```bash
ssh -L 4400:127.0.0.1:4400 \
    -L 4402:127.0.0.1:4402 \
    -L 4404:127.0.0.1:4404 \
    <user>@<host>
```

The browser then uses the same `127.0.0.1` addresses.

## Safety and editing rules

- Read the structure before writing.
- One logical change per `execute` command.
- About 5 to 10 operations maximum per call.
- Re-read the structure after each change.
- Export (or `screenshot`) and look at the PNG after important changes.
- Never replace an existing file without `--force`.
- Never expose the bridge without authentication.
- **Position a board's children in ABSOLUTE coordinates**: `shape.x = board.x + localOffset`
  (same for `y`). `shape.x`/`shape.y` are absolute Page coordinates; if you create a board
  anywhere other than (0,0) and position its children in local coordinates, they land OUTSIDE the board
  and `shape.export()` renders an empty PNG.

## Tests

```bash
python -m unittest discover -s tests -v
```
