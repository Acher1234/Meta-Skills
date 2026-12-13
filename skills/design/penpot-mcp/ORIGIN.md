# Origin

Vendored (copied, not a git submodule) from two upstreams:

- [ar27111994/penpot-mcp — `penpot-mcp/`](https://github.com/ar27111994/penpot-mcp/tree/main/penpot-mcp)
  (MIT, `UPSTREAM_LICENSE`): the four workflow and API references, now in `how-to/`
  (`api-*.md` (split from upstream `penpot-api-patterns.md`), `audit-design-system.md`, `design-to-code*.md`, `prototype-*.md`).
- [penpot/penpot-mcp](https://github.com/penpot/penpot-mcp/tree/develop) (MPL-2.0,
  `UPSTREAM_MPL_LICENSE`): the Penpot plugin source in `plugin-src/` (built into `plugin/`) and
  the API data in `data/`. Changes to the plugin are listed in `BUILD.md`.

Adapted for Meta-Skills: shared CLI under `~/.meta-skills/skills/design/penpot-mcp`,
per-workspace credentials via `$CURRENT_SKILL_DIRECTORY` / `SkillEnv`.

Local additions (not upstream): the direct Python WebSocket bridge replacing the MCP server
(`scripts/direct_bridge.py`, `scripts/cli.py`), headless `connect` / `screenshot`
(`scripts/penpot_session.py`, `scripts/skill_env.py`), the design-system helpers
(`scripts/ds-helpers.js`), `how-to/connect.md`, `how-to/avoid-pitfalls.md`,
`how-to/design-screens.md`, `SKILL.md`, `README.md`, `tests/`.
