"""report.json: resolve source references to URLs and check structure / anchors / translations."""

from __future__ import annotations

from collections.abc import Iterator


def _items(rep: dict) -> Iterator[dict]:
    yield from rep.get("top", [])
    for t in rep.get("focus", []):
        yield from t.get("items", [])
    for c in rep.get("categories", []):
        for sb in c.get("subs", []):
            yield from sb.get("items", [])


def resolve_sources(rep: dict, raw: dict) -> list[str]:
    """Turn ["Source", i] / ["Source", i, "label"] into [label, url]; [label, "https://…"] stays.

    An item with a discussion link (Hacker News, Reddit) resolves to the discussion.
    """
    by = {s["source"]: s["items"] for s in raw["sources"]}
    errs = []

    def fix(lst: list, where: str) -> list:
        out = []
        for ref in lst:
            if len(ref) >= 2 and isinstance(ref[1], int):
                name, i = ref[0], ref[1]
                items = by.get(name)
                if items is None or not 0 <= i < len(items):
                    errs.append(f"{where}: no item {name}#{i}")
                    continue
                it = items[i]
                out.append([ref[2] if len(ref) > 2 else name, it.get("discussion") or it["link"]])
            else:
                out.append(ref)
        return out

    for it in _items(rep):
        it["sources"] = fix(it.get("sources", []), it.get("id", "?"))
    for m in rep.get("models", []):
        for key in ("notes", "reviews"):
            for row in m.get(key, []):
                if isinstance(row[-1], list):  # [..., ["Source", i]] -> url
                    r = fix([row[-1]], m["id"])
                    row[-1] = r[0][1] if r else ""
    return errs


def check(rep: dict, primary: dict | None = None) -> list[str]:
    """Problems: missing fields, unresolved refs, dead brief anchors, structure drift vs the primary."""
    errs = []
    for k in ("date", "brief", "top", "categories"):
        if k not in rep:
            errs.append(f"missing {k}")
    ids = [it.get("id") for it in _items(rep)] + [m.get("id") for m in rep.get("models", [])]
    dup = {i for i in ids if ids.count(i) > 1}
    errs += [f"duplicate id {i}" for i in dup]
    errs += [f"brief anchor #{a} has no item" for _, a in rep.get("brief", []) if a not in ids]
    for it in _items(rep):
        if not it.get("sources"):
            errs.append(f"{it.get('id')}: no source")
        for s in it.get("sources", []):
            if not (isinstance(s[1], str) and s[1].startswith("http")):
                errs.append(f"{it.get('id')}: unresolved source {s}")
    for c in rep.get("categories", []):
        if "key" not in c:
            errs.append(f"category {c.get('name')}: missing key")
    for t in rep.get("top", []):
        if "cat_key" not in t:
            errs.append(f"top {t.get('id')}: missing cat_key")
    if primary:
        def shape(r: dict) -> list:
            return ([(i.get("id"), [s[1] for s in i.get("sources", [])]) for i in _items(r)]
                    + [(m.get("id"), m.get("day")) for m in r.get("models", [])] + [a for _, a in r.get("brief", [])])
        a, b = shape(primary), shape(rep)
        if a != b:
            diff = next((f"{x} != {y}" for x, y in zip(a, b) if x != y), f"{len(a)} vs {len(b)} entries")
            errs.append(f"translation drifts from the primary report: {diff}")
        if "ui" not in rep:
            errs.append("translation has no ui object (run `cli.py ui` and translate it)")
    return errs
