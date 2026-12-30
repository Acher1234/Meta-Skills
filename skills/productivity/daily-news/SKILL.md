---
name: daily-news
description: >-
  Daily news brief: pulls the last 24 h from RSS/Atom feeds, YouTube channels,
  Hacker News, Reddit and keyless APIs across 8 categories (finance, dev, devops,
  AI, tech & business, science, cyber, world politics), then the agent writes a
  sourced, summarised report rendered as HTML + Markdown, optionally translated.
  Use when the user asks for the news of the day, a daily brief or press review,
  or invokes /daily-news_*.
disable-model-invocation: true
---

### TO COPY

# daily-news

Per-workspace registration slice. Personal settings live in `{SKILL_PATH}/.env`
(`.env.example`: languages, focus topics, sources to add/remove, Reddit, output dir).

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
~/.meta-skills/.venv/bin/python ~/.meta-skills/skills/productivity/daily-news/scripts/cli.py fetch
```

PowerShell (Windows):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
& "$HOME/.meta-skills/.venv/Scripts/python.exe" "$HOME/.meta-skills/skills/productivity/daily-news/scripts/cli.py" fetch
```

Then follow `~/.meta-skills/skills/productivity/daily-news/references/workflow.md`.

##### END TO COPY

# daily-news

## When to use

"Les news du jour", "daily brief", "revue de presse", "what happened today in AI / cyber…",
`/daily-news_run`. One run = one folder `<DAILY_NEWS_OUTPUT_DIR>/<date>/` (default `~/daily-news/`).

## Slash commands

Run from `~/.meta-skills/skills/productivity/daily-news/` with
`~/.meta-skills/.venv/bin/python scripts/cli.py …` — JSON on stdout. Every command takes `--date`.

| Slash | CLI | Description |
|-------|-----|-------------|
| `/daily-news_run` | — | Full run: [`references/workflow.md`](references/workflow.md) |
| `/daily-news_fetch` | `cli.py fetch [--hours 24]` | All sources → `raw.json`, `focus.json`, `digest.txt` |
| | `cli.py retry` | Re-fetch the sources that failed (YouTube often answers 503 at random) |
| | `cli.py check` | Resolve `["Source", i]` refs to URLs in `report*.json`, list problems |
| | `cli.py ui` | `ui.json`: primary-language labels, input for translations |
| `/daily-news_render` | `cli.py render [--full]` | `report[.<lang>].html` + `.md`; `--full` adds cost, language switcher, removed sources |
| | `cli.py usage --session <jsonl>` | Claude Code session tokens + cost (sub-agents included) → `metrics.json` |
| `/daily-news_models` | `cli.py models [list\|add\|remove]` | AI models followed for 3 days after release |

## References

| File | Read when |
|------|-----------|
| [`references/workflow.md`](references/workflow.md) | Every run: steps, editorial rules, videos, model follow-up |
| [`references/report-schema.md`](references/report-schema.md) | Writing `report.json` |
| [`references/translate.md`](references/translate.md) | Brief for the translation sub-agent |
| [`references/source-ideas.md`](references/source-ideas.md) | Adding sources: candidates per sub-category |
| [`sources.yaml`](sources.yaml) | Built-in sources (users tune them in `.env`, not here) |
| [`examples/`](examples/) | A rendered day (FR + EN) |

## Rules

- Never invent: summaries come from feed excerpts, articles or transcripts you actually read.
  Every item cites its sources.
- Default render is the shareable one (no cost, no switcher). Use `--full` only when asked.
- YouTube transcripts: the `video-transcription` skill (`cli.py captions <url>`), only for
  videos kept in the report. If YouTube blocks the host, set `YOUTUBE_PROXY` in *that* skill's `.env`.
- Reddit needs the user's own API app (`REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET`);
  anonymous Reddit feeds are refused — never work around it.
- Settings are personal: write user-specific sources and topics in `$CURRENT_SKILL_DIRECTORY/.env`, never in the repo.
