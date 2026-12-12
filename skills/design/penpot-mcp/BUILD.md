# Rebuilding the "Penpot Direct Bridge" plugin

The plugin shipped in `plugin/` (minified, used at runtime) is compiled from the
**TypeScript** source versioned in `plugin-src/`.

## Source
- `plugin-src/penpot-plugin/` — the plugin: `src/main.ts` (UI + WebSocket), `src/plugin.ts`
  (orchestration), `src/PenpotUtils.ts` (utils + export), `src/TaskHandler.ts`,
  `src/task-handlers/ExecuteCodeTaskHandler.ts`.
- `plugin-src/common/` — shared types (`@penpot-mcp/common`), imported via relative path.

## Changes from upstream (`penpot/penpot-mcp`)
1. `public/manifest.json` — name "Penpot Direct Bridge".
2. `src/plugin.ts` — UI title "Penpot Direct Bridge".
3. `src/main.ts` — dynamic WebSocket to `window.location.hostname:4402`
   (the local Python bridge), texts "direct Python bridge" (no more "MCP server").
4. `src/PenpotUtils.ts` — `btoa()` method + `exportImage()` returns **base64**
   (instead of a raw `Uint8Array`, which crashed the WebSocket).
5. `index.html` — "Connect to Python bridge" button, warning removed.

## Rebuild (after changing the source)

```bash
cd plugin-src/penpot-plugin
npm install
npm run build            # tsc && vite build  ->  dist/
cp -r dist/* ../../plugin/
```

Then reload the plugin in Penpot. With `python scripts/cli.py connect --file NAME`, the headless
session does this itself (installs/opens the plugin and clicks Connect); manually:
Plugins (Ctrl+Alt+P) → Penpot Direct Bridge → OPEN → Connect to Python bridge.

The `dist/` output contains `plugin.js` (logic), `index.js` + `index.html` (UI),
`manifest.json` (copied from `public/`) and `assets/`.
