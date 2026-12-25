# report.json

```json
{
 "date": "2026-12-25", "lang": "fr",
 "chart_title": "One sentence on the day's mix",
 "sources_note": "1–2 sentences on coverage",
 "brief": [["Bullet text", "item-id"]],
 "top": [{"id": "treve", "cat": "Politique mondiale", "cat_key": "politics",
          "title": "…", "text": "…", "sources": [["BBC World", 0], ["France 24", 3]]}],
 "focus": [{"topic": "JetBrains Focus", "items": [ITEM]}],
 "models": [MODEL],
 "categories": [{"name": "AI", "key": "ai", "subs": [
   {"name": "Labs", "items": [ITEM]},
   {"name": "Nouveaux modèles", "models": true, "items": []}]}],
 "health": [["Source", "why it needs watching"]]
}
```

- **ITEM**: `{"id", "title", "text", "sources", "video"?}`. `id`: short unique slug, used by
  `brief` anchors.
- **sources**: list of
  - `["Source", i]`: item `i` of that source in `digest.txt`; `check` replaces it with
    `[name, url]` (the discussion link for Hacker News / Reddit);
  - `["Source", i, "Label"]`: same, with a display label ("Hacker News (1148 pts)");
  - `["Label", "https://…"]`: any other page you read.
- **categories**: `key` is one of `finance dev devops ai tech-business science cyber politics`
  (the `category` of `raw.json`); `name` is in the report language. Sub-categories are free.
  The sub with `"models": true` is where model cards render (AI category).
- **top**: `cat` = display name, `cat_key` = category key. Top items are not repeated in categories.
- **MODEL**:
  ```json
  {"id": "m-slug", "name": "…", "maker": "…", "day": 0, "summary": "…",
   "cols": ["Model A", "Model B"],
   "bench": [["Benchmark", [81.2, 79.0], "Source", "https://…"]],
   "notes": [["text", "Source", "https://…" or ["Source", i]]],
   "reviews": [["+", "who", "one sentence", "https://…" or ["Source", i]]]}
  ```
  `bench` values align with `cols` (number, string or null); the best of a row is highlighted
  when there are 4+ columns. Tones: `+` positive, `−` negative, `~` mixed.
- Optional: `weekday` (else computed), `window` (`{"reason": "…"}` overrides the default
  "standard 24 h window" label), `ui` (label overrides; required in translations).
- `health` renders only with `render --full`.
