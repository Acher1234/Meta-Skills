# Origin

CLI: [googleworkspace/cli](https://github.com/googleworkspace/cli) (`gws`), npm
`@googleworkspace/cli` **0.22.5**. Upstream license: Apache-2.0.

## `docs/`

| Part | Source |
|------|--------|
| `docs/<service>/helpers/*.md` | Adapted from upstream `skills/gws-<service>-<helper>/SKILL.md` (commit `8e945ee`): frontmatter and upstream links removed, write warnings added |
| `docs/<service>/api/*.md` | Generated from Google Discovery documents (`https://www.googleapis.com/discovery/v1/apis/<api>/<version>/rest`), the same source `gws` reads at run time — revisions 2026-12 |
| `SKILL.md` (router + catalog), `docs/<service>/index.md`, `docs/shared.md` | Written for Meta-Skills (intro, common tasks, notes); every raw command checked with `gws … --dry-run` |

Sign-in (first-party, not from upstream): `scripts/login.py`, `scripts/skill_env.py`, `docs/auth.md`.
The OAuth relay server lives in its own repo: https://github.com/Acher1234/AI-Login.

Model Armor: `gws` 0.22.5 exposes only its helpers, so no `api/` folder.

Refresh (maintainers only, never run by the skill): bump `package.json`, then
`meta-scripts/gen_docs.py --upstream <googleworkspace/cli clone> --check` — regenerates every
`docs/<service>/` (helpers, `api/`, `index.md`) and dry-runs each command; `docs/shared.md` is kept.
Intros, common tasks and notes live in `meta-scripts/gen_docs_services.py`.
Design choices (docs vs run-time `gws` discovery, token measures): [arch.md](arch.md).
