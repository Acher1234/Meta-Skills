# Translating a report

Input: `report.json` (primary language) and `ui.json`, the UI labels of the primary language (`cli.py ui` writes it).
Output: `report.<lang>.json`, same structure, for one target language.

Translate:
- every human-readable string: titles, texts, `brief` texts, `sources_note`, `chart_title`,
  `window.reason` and `weekday` if present, category / sub-category names, focus topic names,
  model `summary`, `notes` texts, `reviews` texts, benchmark row names, `health` texts;
- the `ui` object: every label of the primary UI, same keys. Keep `{placeholders}` as is;
  `months` becomes the 12 month names of the target language.

Never change:
- `id`, `key`, `cat_key`, anchors in `brief` (second element), URLs, source names,
  people's and product names, numbers, prices, dates, model names, benchmark scores, tones (`+ − ~`).
- the structure: same lists, same order, same lengths.

Set `"lang": "<lang>"`. Translate the meaning, not word for word: short news style, as a
native editor of that language would write it. Keep currency and units, adapt typography
(e.g. no space before `:` in English).
