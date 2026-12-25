# Daily run

`P=~/.meta-skills/.venv/bin/python; C=~/.meta-skills/skills/productivity/daily-news/scripts/cli.py`
with `CURRENT_SKILL_DIRECTORY` set (see `SKILL.md`). Paths below are in the run dir the commands print.

## 1. Collect

1. `$P $C fetch` → summary: sources OK / failed, focus hits, models in follow-up, `digest` path.
2. Failures: `$P $C retry` once (YouTube 503s are often transient). A source that keeps failing:
   tell the user and suggest adding it to `DAILY_NEWS_SOURCES_REMOVE`; never drop it yourself.
3. Read `digest.txt`: one line per item, `[i] title :: excerpt`, grouped by source. `i` is the
   item index you cite as `["Source", i]`.

## 2. Dig

- Open the articles you need for an accurate summary (web fetch). Excerpt-only items get a
  title-level line, no invented details.
- YouTube items (`[video]`) worth keeping: transcript via the `video-transcription` skill
  (`cli.py captions <url>`), summarise it, set `"video": true`. No captions → title + description.
- Hacker News / Reddit items carry a discussion link: cite them for reactions.

## 3. AI models (3-day follow-up)

- New model today (lab announcement, API release, open weights) →
  `$P $C models add --id m-<slug> --name "<name>" --maker "<maker>"`.
- `fetch` lists every model followed (day 0 to 3; dropped after day 3). Each gets a card in the
  AI section, `"day"` as printed:
  - **Day 0**: benchmarks from the announcement *and* independent ones (Artificial Analysis,
    LMArena, model card), price, context, availability. Label vendor-only numbers as such.
  - **Days 1–3**: reviews — the user's subreddits, Reddit, Hacker News threads, blogs, YouTube
    reviews — each `[tone + − ~, who, one sentence, link]`, plus independent benchmarks published
    since. Nothing new → say so in one line.

## 4. Write `report.json` (primary language = first of `langs`)

Schema: `report-schema.md`. Editorial rules:
- Each item in **one** category, the most specific. Merge items covering the same story into one,
  citing every source.
- Text: 1–3 short sentences — facts, figures, why it matters. Empty text is fine for minor items.
- `top`: the 3 stories most covered across sources. `brief`: 6–9 bullets, each anchored to an id.
- `focus`: one entry per topic of `focus.json`, in that order; nothing found → empty `items`.
- `sources_note`: 1–2 sentences — what dominates, which sources were thin or failed, the user's
  added sources (★).
- Skip ads, deals, horoscopes, duplicates; keep minor but real news over filler.

`$P $C check` → fix every problem until `ok` is true.

## 5. Translate (when `langs` has more than one)

`$P $C ui`, then one cheaper sub-agent per extra language with `translate.md`, input
`report.json` + `ui.json`, output `report.<lang>.json`. Then `$P $C check` again: it flags any
drift from the primary report (ids, URLs, model days, anchors).

## 6. Render and deliver

`$P $C render` → `report.html` / `.md` per language. For the cost section:
`$P $C usage --session <session jsonl>` then `render --full`.
Give the user the file paths and a short digest: top stories, model cards, focus, failures.
Share or upload only when asked.
