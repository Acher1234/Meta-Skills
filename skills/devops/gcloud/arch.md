# gcloud — architecture

Maintainer notes (agents don't need this file).

## Layout

| Part | Role |
|------|------|
| `SKILL.md` | `TO COPY` slice (`CLOUDSDK_CONFIG` per registered skill, no prompts), router, main groups |
| `docs/shared.md`, `docs/auth.md` | Hand-written: output formats, safety rules, sign-in modes, errors |
| `docs/groups.md` (+ parts) | Generated catalog of the 133 GA groups |
| `docs/<group>/index.md` (+ parts) | Generated: description + one row per resource file |
| `docs/<group>/<resource>.md` | Generated: every command of the resource (per-command files above 1900 tokens) |
| `meta-scripts/gen_docs.py` | Maintainers only: regenerates `docs/` from `gcloud meta cli-trees update` JSON |

## Choices

- **Per-skill config**: `CLOUDSDK_CONFIG={SKILL_PATH}/.gcloud` keeps credentials next to the registered
  skill (repo rule) and away from the user's own `~/.config/gcloud`.
- **Docs only**: the skill runs no code of its own (like `gh-cli`); it points to gcloud commands.
  Sign-in = the user runs `gcloud auth login --no-launch-browser` in their terminal (interactive, so
  never started by the agent). Planned: browser shared over CDP via AI-Login.
- **Docs from the CLI tree, not hand-written**: 5974 GA commands. Each command keeps what an agent
  needs to build the call without running `--help`: synopsis (required args), up to 2 official
  examples, up to 5 described key flags (required, used in examples, `--region/--zone/--location`),
  up to 20 other flag names. `--help` covers the rest.
- **Size**: ~780k tokens in ~1830 files (8.4 MB), but an agent reads 3 files per lookup
  (`groups` or `index`, resource file): ~300–1900 tokens each. Every file ≤ 2000 tokens.
- **Alpha / beta** not generated (would roughly triple the size); `shared.md` points to them.
