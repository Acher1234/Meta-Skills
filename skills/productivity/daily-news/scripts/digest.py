"""Focus matching, the text digest the agent curates from, and the 3-day model follow-up state."""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

FOLLOW_DAYS = 3


def focus(raw: dict, topics: list[tuple[str, list[str]]]) -> dict:
    res = []
    for name, kws in topics:
        rx = re.compile(r"\b(" + "|".join(map(re.escape, kws)) + r")\b", re.I)
        hits = []
        for s in raw["sources"]:
            for i, it in enumerate(s["items"]):
                m = rx.search(f"{it.get('title', '')} {it.get('summary') or ''}")
                if m:
                    hits.append({"ref": [s["source"], i], "title": it["title"], "match": m.group(0)})
        res.append({"topic": name, "keywords": kws, "items": hits})
    return {"topics": res}


def digest(raw: dict, focus_res: dict, models: list[dict]) -> str:
    """One line per item, "[i] title :: summary", grouped by source — what the agent reads to curate."""
    lines = [f"# window {raw['since'][:16]}Z -> {raw['generated_at'][:16]}Z ({raw['hours']} h)"]
    bad = [f"{s['source']} ({s.get('error', '')[:60]})" for s in raw["sources"] if not s["ok"]]
    if bad:
        lines.append("# failed: " + "; ".join(bad))
    for t in focus_res["topics"]:
        hits = ", ".join(f"{h['ref'][0]}#{h['ref'][1]}" for h in t["items"]) or "none"
        lines.append(f"# focus {t['topic']}: {hits}")
    for m in models:
        lines.append(f"# model follow-up: {m['id']} {m['name']} ({m['maker']}) day {m['day']}")
    for s in raw["sources"]:
        if not s["items"]:
            continue
        lines.append(f"## {s['category']}/{s['sub']} · {s['source']}{' ★' if s.get('user') else ''} · {len(s['items'])}")
        for i, it in enumerate(s["items"]):
            extra = " [video]" if s["kind"] == "yt" else ""
            lines.append(f" [{i}]{extra} {it['title']} :: {(it.get('summary') or '')[:200]}")
    return "\n".join(lines) + "\n"


def _state(state_dir: Path) -> Path:
    state_dir.mkdir(parents=True, exist_ok=True)
    return state_dir / "models.json"


def models_list(state_dir: Path, today: date, prune: bool = True) -> list[dict]:
    """Tracked models with their day (0 = release day); drops those past day FOLLOW_DAYS."""
    p = _state(state_dir)
    data = json.loads(p.read_text()) if p.exists() else []
    live = []
    for m in data:
        m["day"] = (today - date.fromisoformat(m["released"])).days
        if m["day"] <= FOLLOW_DAYS:
            live.append(m)
    if prune:
        p.write_text(json.dumps([{k: v for k, v in m.items() if k != "day"} for m in live], ensure_ascii=False, indent=1))
    return live


def models_add(state_dir: Path, mid: str, name: str, maker: str, released: str) -> dict:
    p = _state(state_dir)
    data = [m for m in (json.loads(p.read_text()) if p.exists() else []) if m["id"] != mid]
    entry = {"id": mid, "name": name, "maker": maker, "released": released}
    p.write_text(json.dumps(data + [entry], ensure_ascii=False, indent=1))
    return entry


def models_remove(state_dir: Path, mid: str) -> bool:
    p = _state(state_dir)
    data = json.loads(p.read_text()) if p.exists() else []
    kept = [m for m in data if m["id"] != mid]
    p.write_text(json.dumps(kept, ensure_ascii=False, indent=1))
    return len(kept) != len(data)
