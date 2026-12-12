---
name: penpot-mcp
description: >-
  Operate an open Penpot design directly from Python, without an MCP server.
  Use to read pages/shapes/tokens, execute Plugin API JavaScript, or export and
  import images via the direct CLI. Also connects headlessly with the
  `.env` login (`connect`). Trigger: "Penpot", "penpot-mcp", "export board",
  "read design", "design system", "/penpot-mcp_*".
disable-model-invocation: true
---

### TO COPY

# penpot-mcp

Per-workspace registration slice. Credentials live in `{SKILL_PATH}/.env`.
No MCP server is configured or called by this skill.

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
```

PowerShell (Windows):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
```

##### END TO COPY

# penpot-mcp

Drive an open Penpot design from Python through a direct WebSocket bridge and the bundled
browser plugin (the Penpot Plugin API is the only way to read and change the canvas).

```bash
cd ~/.meta-skills/skills/design/penpot-mcp
~/.meta-skills/install.sh pip init .   # first run only
~/.meta-skills/.venv/bin/python scripts/cli.py ...
```

## Commands

| Slash | CLI | Description |
|-------|-----|-------------|
| `/penpot-mcp_files` | `files` | List teams, projects and files (`.env` login) |
| `/penpot-mcp_connect` | `connect --file NAME\|ID` (or `--new NAME`) | Headless Penpot + plugin connected; runs until stopped |
| `/penpot-mcp_screenshot` | `screenshot --output PATH` | PNG of the canvas from the running `connect` |
| `/penpot-mcp_serve` | `serve` | Plugin server + bridge for your own browser |
| `/penpot-mcp_status` | `status` | Bridge and plugin connection |
| `/penpot-mcp_overview` | `overview` | Penpot workflow and Plugin API overview |
| `/penpot-mcp_api-types` | `api-types` | Documented Plugin API types |
| `/penpot-mcp_api-info` | `api-info TYPE [MEMBER]` | A type's or member's documentation |
| `/penpot-mcp_execute` | `execute --code CODE` (or `--file F`) | Run JavaScript in the plugin |
| `/penpot-mcp_export` | `export SHAPE_ID --output PATH` | Export a shape/fill to PNG/SVG |
| `/penpot-mcp_import` | `import FILE` | Import a local raster image |

## Files to read BEFORE acting

Read the file of the task at hand first; they hold the verified steps and pitfalls that
`SKILL.md` leaves out.

| File | What it contains | Read when |
|------|------------------|-----------|
| `how-to/connect.md` | `.env` setup, `connect` / manual connection steps, connection pitfalls | Always first, before any other command touches the canvas |
| `how-to/avoid-pitfalls.md` | Plugin API calls that fail silently (z-order, async text/tokens, token names, variants, export) | Before writing any `execute` code |
| `how-to/write-plugin-code.md` | Plugin API reference: shapes, text, layout, tokens, components, variants, export code | When you need the exact API call for a change |
| `how-to/design-screens.md` | Design-system method: 3-tier tokens, build order, component catalog, reuse code, done checklist | Before building or recreating any screen, token set, logo, icon or component |
| `scripts/ds-helpers.js` | Verified JS helpers (`TOK`, `board`, `flex`, `inst`, `setText`, `makeIcon`, `setVariants`, `relayout`…) | Prepend to every build script (usage in `design-screens.md`) |
| `how-to/audit-design-system.md` | Prompts to audit, migrate or normalize tokens, manage the component library, update palette/brand, check consistency across files | When reviewing, cleaning or rebranding an existing design system |
| `how-to/design-to-code.md` | Extracting specs, tokens and structure to generate front-end code | When turning a Penpot design into code |
| `how-to/prototype.md` | Flows, interactions, overlays and animations | When adding prototype interactions |

`README.md`, `GUIDE_SIMPLE.md`, `CODE_EXPLICATION.md` and `BUILD.md` are for humans
maintaining the skill (bridge protocol, Python code, plugin rebuild): not needed to use it.

## Rules

- Read before writing (`penpotUtils.shapeStructure(penpot.root, 3)`), change in small
  batches, then `export` / `screenshot` and look: a successful call is not visual proof.
- Never raw hex/px: bind tokens. Never redraw a repeated element: use a component instance.
- Confirm with the user before destructive canvas changes or creating files.
- Keep the bridge on localhost; use an SSH tunnel for a remote machine.
