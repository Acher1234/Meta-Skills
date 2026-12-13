# Python code explanation — direct Penpot skill

This document explains the code of the `penpot-mcp` skill, which drives Penpot without an MCP server.

## Files involved

```text
skills/design/penpot-mcp/
├── scripts/
│   ├── cli.py             ← user commands (argparse)
│   ├── direct_bridge.py   ← WebSocket bridge + local server
│   ├── skill_env.py       ← PenpotSkillEnv: reads the skill .env
│   ├── penpot_session.py  ← PenpotApi (RPC) + PenpotSession (headless Playwright)
│   └── ds-helpers.js      ← JS helpers to prepend to execute scripts
├── plugin/                ← compiled Penpot plugin (loaded in the browser)
├── how-to/                ← task guides (connect, avoid-pitfalls, api-* Plugin API reference,
│                            design-screens, audit-design-system, design-to-code*, prototype-*)
├── data/
│   ├── api_types.yml      ← documentation of the Penpot API types
│   └── prompts.yml        ← usage guide printed by the overview command
├── tests/test_cli.py      ← offline unit tests
└── requirements.txt       ← Python dependencies (websockets, PyYAML, ...)
```

## 1. `direct_bridge.py` — the bridge

### Classe `DirectBridge`

This is the core of the skill. It holds:

```python
self.plugin_socket = None                 # plugin WebSocket connection
self.pending = {}                          # task id → asyncio future
```

It exposes a `connected` property:

```python
@property
def connected(self) -> bool:
    return self.plugin_socket is not None
```

### `plugin_handler(websocket)`

This coroutine is called when the Penpot plugin connects on port 4402.

```python
async def plugin_handler(self, websocket):
    if self.connected:
        await websocket.close(code=1013, reason="...")   # one plugin at a time
        return

    self.plugin_socket = websocket
    try:
        async for raw_message in websocket:
            response = json.loads(raw_message)             # plugin response
            future = self.pending.pop(response["id"], None)
            if future is None or future.done():
                continue
            if response.get("success"):
                future.set_result(response.get("data"))
            else:
                future.set_exception(BridgeError(...))
    finally:
        self.plugin_socket = None
        # on disconnect, all pending tasks fail
```

Points importants :

- The plugin is the only authority allowed to modify the design.
- Each response carries the `id` of the task waiting for it.
- If the plugin disconnects, pending tasks are cleanly interrupted.

### `execute(code, timeout)`

This method sends a command to the plugin:

```python
async def execute(self, code, timeout=30):
    if not code.strip():
        raise BridgeError("JavaScript code cannot be empty")
    if not self.connected:
        raise BridgeError("No Penpot Direct Bridge plugin is connected...")

    task_id = str(uuid.uuid4())
    future = loop.create_future()
    self.pending[task_id] = future
    request = {"id": task_id, "task": "executeCode", "params": {"code": code}}

    await self.plugin_socket.send(json.dumps(request))
    return await asyncio.wait_for(future, timeout=timeout)
```

The message sent to the plugin is exactly:

```json
{
  "id": "uuid",
  "task": "executeCode",
  "params": {
    "code": "return penpotUtils.getPages();"
  }
}
```

### `control_handler(reader, writer)`

The CLI does not talk to the WebSocket directly. It sends a JSON line on the local socket 4404.

```python
async def control_handler(self, reader, writer):
    line = await reader.readline()
    request = json.loads(line)
    action = request.get("action")

    if action == "status":
        result = {"plugin_connected": self.connected, ...}
    elif action == "execute":
        result = await self.execute(...)
    else:
        raise BridgeError(f"Unknown control action: {action!r}")

    writer.write(json.dumps({"ok": True, "data": result}).encode() + b"\n")
```

Bridge response to the CLI:

```json
{"ok": true, "data": "..."}
```

or

```json
{"ok": false, "error": "message"}
```

### Serveur HTTP du plugin

`PluginHTTPServer` serves the static plugin on port 4400 (`PENPOT_PLUGIN_PORT`), with CORS and no request log:

```python
class CorsPluginRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
```

### `run(...)`

`serve` starts the three services together:

```python
async def run(self, host, websocket_port, http_port, control_port):
    self.start_plugin_http(host, http_port)           # HTTP server in a separate thread

    async with websockets.serve(self.plugin_handler, host, websocket_port, max_size=64MB):
        async with await asyncio.start_server(self.control_handler, "127.0.0.1", control_port):
            print("Plugin manifest: ...")
            print("Direct WebSocket: ...")
            print("CLI control: ...")
            await asyncio.Future()                     # keep running
```

### `request_control(action, control_port, ...)`

Function used by the CLI to talk to the bridge:

```python
async def request_control(action, control_port, **payload):
    reader, writer = await asyncio.open_connection("127.0.0.1", control_port, ...)
    writer.write(json.dumps({"action": action, **payload}).encode() + b"\n")
    await writer.drain()
    line = await reader.readline()
    response = json.loads(line)
    ...
```

If the bridge is not running, it raises a clear error:

```text
The direct bridge is not running on 127.0.0.1:4404.
Start it with 'python scripts/cli.py serve'.
```

## 2. `cli.py` — the commands

### argparse structure

```python
sub = parser.add_subparsers(dest="command", required=True)
```

Eleven commands are declared:

| Command | Function |
|---|---|
| `overview` | `command_overview` |
| `api-types` | `command_api_types` |
| `api-info` | `command_api_info` |
| `status` | `command_status` |
| `execute` | `command_execute` |
| `export` | `command_export` |
| `import` | `command_import` |
| `serve` | `command_serve` |
| `files` | `command_files` |
| `connect` | `command_connect` |
| `screenshot` | `command_screenshot` |

Each subcommand points to its handler via `set_defaults(handler=...)`.

### `main()`

```python
def main():
    args = parser.parse_args()
    try:
        args.handler(args)
        return 0
    except (BridgeError, OSError, yaml.YAMLError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
```

### Loading the API documentation

```python
def load_api_docs():
    path = DATA_DIR / "api_types.yml"
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}
```

### `command_execute`

The JavaScript code comes from one of three sources:

```python
if args.file:
    code = Path(args.file).read_text(encoding="utf-8")
elif args.code is not None:
    code = args.code
else:
    code = sys.stdin.read()

result = asyncio.run(request_control("execute", args.control_port, code=code, timeout=args.timeout))
```

### `decode_byte_data`

Penpot returns images as a JSON object (a Uint8Array converted to an object):

```python
def decode_byte_data(data):
    if isinstance(data, str):
        try:
            return base64.b64decode(data, validate=True)
        except ValueError:
            return data.encode("utf-8")
    if isinstance(data, list):
        return bytes(data)
    if isinstance(data, dict):
        keys = sorted(data, key=lambda key: int(key))
        return bytes(data[key] for key in keys)
    raise BridgeError(...)
```

### `command_export`

It builds the JavaScript code sent to the plugin:

```python
shape_code = "penpot.selection[0]" if args.shape_id == "selection" \
             else f"penpotUtils.findShapeById({json.dumps(args.shape_id)})"
code = f'return penpotUtils.exportImage({shape_code}, {json.dumps(args.mode)}, {as_svg});'
```

The result is written to an absolute path, without overwriting by default.

### `command_import`

It reads the image as base64 and generates the JavaScript code:

```python
encoded = base64.b64encode(source.read_bytes()).decode("ascii")
code = f"""
    const rectangle = await penpotUtils.importImage(
        {json.dumps(encoded)}, {json.dumps(mime_type)}, {json.dumps(source.name)},
        {json.dumps(args.x)}, {json.dumps(args.y)},
        {json.dumps(args.width)}, {json.dumps(args.height)});
    return {{ shapeId: rectangle.id }};
"""
```

### `command_files`

Logs in through `login()` and prints `api.tree()` (teams → projects → files) as JSON.

### `command_connect`

Headless connection, in order:

```python
api = login()                                   # PenpotApi logged in with the .env credentials
team_id, file_id = api.create_file(args.new, ENV.team()) if args.new \
                   else api.find_file(args.file, ENV.team())
bridge = ensure_bridge(args.control_port, ENV.plugin_port())   # starts `serve` as a child if none runs
with PenpotSession(api, manifest, environ=ENV.browser_values()) as session:
    session.open_file(team_id, file_id)
    session.open_plugin()                       # installs/opens the plugin and clicks Connect
    wait_plugin_connected(args.control_port)
    ...                                         # prints {"connected": true, ...}, then loops
```

The loop keeps the process alive and serves screenshot requests. SIGTERM is turned into `KeyboardInterrupt` so the browser and the bridge child are closed cleanly.

### `command_screenshot`

`connect` and `screenshot` are separate processes, so they talk through files in the temp directory: `screenshot` writes the target path to `penpot-connect-<control_port>.req`; the `connect` loop takes the screenshot, deletes the `.req` file and writes a `.done` file; `screenshot` waits for it (`--timeout`) and prints the output path and size. If nothing answers, it fails with "No `connect` session answered".

## 3. `skill_env.py` — configuration

`PenpotSkillEnv` (instance `ENV`) reads `$CURRENT_SKILL_DIRECTORY/.env` through `meta-skill-common` (`HttpSkillEnv` + `BrowserSkillEnv`):

| Key | Role |
|---|---|
| `PENPOT_URL` | Penpot base URL (required, trailing `/` stripped) |
| `PENPOT_EMAIL` | Login (required) |
| `PENPOT_PASSWORD` | Password (required) |
| `PENPOT_TEAM` | Optional team name/id to disambiguate files |
| `PENPOT_PLUGIN_PORT` | Plugin HTTP port, default `4400` |

Accessors: `url()`, `email()`, `password()`, `team()`, `plugin_port()`. Credentials are never stored in the library.

## 4. `penpot_session.py` — headless Penpot

### `PenpotApi`

Thin Penpot RPC client (`/api/rpc/command`):

- `rpc(command, **params)` — generic call; `login(email, password)` — authenticates; `cookies()` — session cookies reused by the browser.
- `tree()` — teams → projects → files; `find_file(file, team)` — resolves a name or id (fails if ambiguous); `create_file(name, team)` — creates a file.

### `PenpotSession`

Context manager on top of the shared `Browser` (Playwright, headless Chromium, falls back to installed Chrome):

- `open_file(team_id, file_id)` — injects the login cookies, opens the workspace and waits for the plugin runtime.
- `open_plugin()` — opens the plugin manager (Ctrl+Alt+P), installs the plugin from the manifest URL if absent (Install → Allow), opens it and calls `click_connect()`, which presses the plugin's Connect button.
- `screenshot(path)` — fits the page in view (Shift+1) and saves a PNG.

`DEBUG_WITH_UI_DISPLAYED=1` shows the browser window.

## 5. `ds-helpers.js`

Not Python: a verified JavaScript library (`TOK`, `board`, `flex`, `inst`, `setText`, `makeIcon`, `setVariants`, `relayout`…) prepended to `execute` build scripts. Usage is described in `how-to/design-screens.md`.

## 6. Code safety

- `execute` refuses empty code.
- `execute` checks that the plugin is connected before sending.
- `control_handler` only listens on `127.0.0.1`.
- `request_control` only connects to `127.0.0.1`.
- `export` and `screenshot` require an absolute path and `--force` to overwrite.
- `import` refuses unsupported formats.
- `max_size=64MB` limits the size of WebSocket messages.
- Credentials come only from the skill `.env`, never from the repository.

## 7. Unit tests

`tests/test_cli.py` checks, without network:

- byte decoding;
- case-insensitive API type lookup;
- absolute path validation;
- refusal to overwrite;
- the default values of `export`;
- the absence of any MCP command or option in the CLI.

Run the tests:

```bash
python -m unittest discover -s tests -v
```
