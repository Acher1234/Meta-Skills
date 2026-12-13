# How to connect to a Penpot file

The plugin must be connected before any `execute`, `export` or `import`.

## Automatic (recommended)

1. Fill `PENPOT_URL`, `PENPOT_EMAIL`, `PENPOT_PASSWORD` (optional `PENPOT_TEAM`) in
   `$CURRENT_SKILL_DIRECTORY/.env` (template `.env.example`).
2. Find the file: `python scripts/cli.py files`.
3. Run in the background: `python scripts/cli.py connect --file "<name or id>"`
   (`--new NAME` creates a file in Drafts: confirm with the user first).
   It starts the bridge if needed, opens the file in headless Chrome, installs/opens the
   plugin, clicks Connect, prints `{"connected": true, ...}` and keeps running.
4. Check: `python scripts/cli.py status` → `"plugin_connected": true`.
5. Canvas picture while it runs: `python scripts/cli.py screenshot --output /abs/path.png`.
6. Stop it (Ctrl+C / SIGTERM) before connecting another file: one plugin per bridge.

`DEBUG_WITH_UI_DISPLAYED=1` shows the browser window.

## Manual (your own browser)

`python scripts/cli.py serve`, open the design, **Plugins** → paste
`http://127.0.0.1:4400/manifest.json` → Install → Allow → Open → **Connect to Python bridge**.

## Pitfalls (verified on Penpot 2.19)

- Load the plugin ONLY through **Plugins → URL + Allow**. Any other way (`ɵloadPlugin`)
  lets you draw shapes, but `addSet` / `createColor` / `createComponent` silently return
  `null` (no `library:write`). `ɵloadPluginByUrl` fails with "Invalid manifest".
- Plain-HTTP remote Penpot + plugin on `127.0.0.1`: Chrome Private Network Access blocks the
  manifest (CORS "loopback"). `connect` adds the Chrome flags; your own browser needs an
  HTTPS or localhost Penpot.
- `Ctrl+Alt+P` (plugin manager) is ignored until the canvas has focus: click, retry.
  An empty manager has no "Installed plugins" header. Trash asks "Remove plugin".
- Playwright's sync API owns the event loop: call the bridge from a worker thread.
- Wait a few seconds after the last write before switching file (no `waitForSave` in 2.19).
