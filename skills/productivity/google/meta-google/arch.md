# meta-google — architecture

Maintainer notes (agents don't need this file). Why the skill ships pre-generated docs instead of
letting the agent discover commands with `gws` at run time.

## Layout

| Part | Role |
|------|------|
| `SKILL.md` | Hub `TO COPY` slice (env + `gws` on PATH), generic `TO COPY SUB-SKILL` slice, router, sub-skill catalog |
| `scripts/` (`login.py`, `skill_env.py`), `docs/auth.md` | Run time: env loading and sign-in through AI-Login (`relay` default, `enterprise`) or `local`; sub-skill `google-auth` |
| `docs/shared.md` | Syntax, flags, exit codes, safety rules (hand-written) |
| `docs/<service>/index.md` | Common tasks, helpers, resource table |
| `docs/<service>/helpers/*.md` | `+` shortcuts, adapted from upstream gws skills |
| `docs/<service>/api/*.md` | Generated per resource (or per method above 1900 tokens): example command with `--json` body, one-line example output, params |
| `meta-scripts/` | Maintainers only, never run by the skill: `gen_docs.py` regenerates `docs/<service>/` from Discovery, `--check` dry-runs every command |

## Docs vs run-time discovery

Tokens for one lookup (cl100k, measured 2026-12-25, gws 0.22.5):

| What the agent reads | Tokens | Has examples |
|---|---|---|
| `docs/calendar/api/events/insert.md` | ~394 | body + output |
| `docs/calendar/index.md` | ~928 | common tasks |
| `gws calendar events --help` | ~286 | no (method names only) |
| `gws schema gmail.users.messages.list` | ~764 | no |
| `gws schema calendar.events.insert` | ~7,000 | no |

Run-time discovery costs 2–3 tool calls (`--help` then `gws schema`) and several thousand tokens,
with no example output and no write warnings. Docs are loaded one file at a time, so their total
size (~152k tokens across ~290 files) is never paid at once.

**Decision:** keep generated docs; `gws schema <service>.<resource>.<method>` stays as the fallback
for full request/response schemas.

**Cost:** ~290 files in the repo, and a `gen_docs.py --check` run on each `gws` bump (see `ORIGIN.md`).

## Generated method format

Minimum tokens: no HTTP path, return type, per-method scopes or param location. Examples are built
from the Discovery schema, not from real responses: first fields only, output-only fields
dropped from bodies, int64 as strings, `…` / `1` = any value.
