# penpot-mcp — direct Python CLI

Operate an open Penpot design from Python **without running or configuring an MCP server**.
The historical skill name is kept for continuity, but the implementation is a direct bridge:

```text
Python CLI → localhost control socket → Python WebSocket bridge → Penpot Direct Bridge plugin → open Penpot design
```

Penpot itself, an open design, and the bundled browser plugin remain required. The Plugin
API does not expose canvas mutation through a public REST endpoint; the browser plugin is
the execution context. The MCP server is not involved.

## Commands

| Command | Purpose |
|---|---|
| `files` | List teams, projects and files with the `.env` login |
| `connect` | Open a file in headless Chrome, install/open the plugin and connect it (long-running) |
| `screenshot` | Save a PNG of the canvas from the running `connect` session |
| `serve` | Serve the bundled plugin and run the Python WebSocket/control bridge |
| `status` | Check whether the bridge is running and a plugin is connected |
| `overview` | Print the bundled Penpot workflow and Plugin API overview |
| `api-types` | List the 88 documented Plugin API types |
| `api-info TYPE [MEMBER]` | Print a type's documentation, or one member |
| `execute` | Execute JavaScript in the connected Penpot plugin |
| `export SHAPE_ID` | Export a shape or image fill as PNG/SVG to an absolute path |
| `import FILE` | Import a local JPEG/PNG/GIF/WebP as an image-filled rectangle |

## Automatic connection (`connect`)

Fill the registered `.env` (template `.env.example`): `PENPOT_URL`, `PENPOT_EMAIL`,
`PENPOT_PASSWORD` (optional `PENPOT_TEAM`, `PENPOT_PLUGIN_PORT`). Then:

```bash
~/.meta-skills/.venv/bin/python scripts/cli.py files                       # find the file
~/.meta-skills/.venv/bin/python scripts/cli.py connect --file "My design"  # keep it running
~/.meta-skills/.venv/bin/python scripts/cli.py status                      # plugin_connected: true
```

`connect` logs in through the RPC API, starts `serve` when no bridge listens, opens the file in
headless Chrome (Private Network Access flags included), installs the plugin from the plugin
manager when the profile does not have it yet (accepting the permission dialog), opens it and
clicks Connect. Ctrl+C or SIGTERM closes the browser and the bridge it started.
`DEBUG_WITH_UI_DISPLAYED=1` shows the window. Pitfalls: `how-to/connect.md`.

## First run (manual browser)

From the library skill directory after registration:

```bash
cd ~/.meta-skills/skills/design/penpot-mcp
~/.meta-skills/install.sh pip init .
~/.meta-skills/.venv/bin/python scripts/cli.py serve
```

Keep `serve` running. Its default listeners are local:

- Plugin files: `http://127.0.0.1:4400/manifest.json`
- Plugin WebSocket: `ws://127.0.0.1:4402`
- CLI control socket: `127.0.0.1:4404` (localhost only)

Then in Penpot:

1. Open the target design.
2. Open **Plugins → Load from URL**.
3. Load `http://127.0.0.1:4400/manifest.json`.
4. In the **Penpot Direct Bridge** panel, click **Connect to Python bridge**.
5. Keep that Penpot tab open; MCP acts only through the focused plugin context.

Install the plugin through **Plugins → Load from URL** (not a console hook): Penpot stores its
permissions in the profile, and without them library/token writes silently return `null`. If
Penpot is served over plain HTTP from another host, Chrome blocks the `127.0.0.1` manifest
(Private Network Access); see `how-to/connect.md`.

## Verify the connection

```bash
~/.meta-skills/.venv/bin/python scripts/cli.py status
```

Expected when connected:

```json
{
  "plugin_connected": true,
  "transport": "direct-websocket-python",
  "mcp_required": false
}
```

## Inspect before writing

```bash
~/.meta-skills/.venv/bin/python scripts/cli.py execute --code \
  'return penpotUtils.getPages();'

~/.meta-skills/.venv/bin/python scripts/cli.py execute --code \
  'return penpotUtils.shapeStructure(penpot.root, 3);'

~/.meta-skills/.venv/bin/python scripts/cli.py execute --code \
  'return penpot.library.local.tokens.sets.map(s => [s.name, s.active, s.tokens.length]);'
```

Rules for mutation:

1. Read pages, structure, tokens and components first.
2. Describe the intended change before writing.
3. Use one logical unit and about 5–10 shape operations per `execute` call.
4. Re-read the structure after each batch.
5. Use `shape.resize(width, height)` for dimensions and
   `penpotUtils.setParentXY(shape, x, y)` for parented coordinates.
6. After `penpot.openPage(page)`, use a separate call before writing.
7. Export and visually inspect the affected board after meaningful changes.

## API documentation

```bash
python scripts/cli.py overview
python scripts/cli.py api-types
python scripts/cli.py api-info Board
python scripts/cli.py api-info Board addFlexLayout
```

The documentation is bundled from Penpot's upstream API data and works offline.

## Export

Export the currently selected shape:

```bash
python scripts/cli.py export selection --format png \
  --output /abs/path/check.png
```

Export a known shape id:

```bash
python scripts/cli.py export 00000000-0000-0000-0000-000000000000 \
  --format svg --output /abs/path/board.svg
```

Defaults are safe: the output path must be absolute and existing files are not
overwritten unless `--force` is passed. In fill mode, the raw stored image is
written; choose an extension matching that source.

## Import an image

```bash
python scripts/cli.py import /abs/path/logo.png \
  --x 100 --y 100 --width 400
```

Supported: JPEG, PNG, GIF and WebP. If only width or only height is passed,
the other dimension follows the image's aspect ratio.

## Remote browser note

The secure default is local-only. If Penpot is opened from another computer, use
SSH forwarding from that computer rather than exposing unauthenticated canvas
execution to the LAN:

```bash
ssh -L 4400:127.0.0.1:4400 \
    -L 4402:127.0.0.1:4402 \
    -L 4404:127.0.0.1:4404 \
    <user>@<host>
```

The browser then uses the same localhost URLs while the bridge stays private.

## Limitations

- The plugin can operate only on the design currently open and focused in Penpot.
- One plugin connection is supported at a time.
- The Python bridge executes arbitrary Plugin API JavaScript; keep listeners on
  localhost unless authentication is added.
- Export and structural verification are complementary; always verify structure
  after mutations and visually inspect the exported result.
- The Penpot RPC API is used only to log in, list files and create a file
  (`files`, `connect`); everything else goes through the plugin.

## Development verification

```bash
~/.meta-skills/.venv/bin/python -m unittest discover -s tests
```

Integration: `connect` to a test file, then `execute`, `export` and `screenshot`.
