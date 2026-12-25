"""Fetch every source (RSS/Atom, YouTube channel feeds, Hacker News, HF papers, CISA KEV, Reddit API)."""

from __future__ import annotations

import base64
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

import yaml

UA = "Mozilla/5.0 (X11; Linux x86_64) daily-news/0.1"
REDDIT_UA = "script:daily-news:0.1 (meta-skills)"
YT = "https://www.youtube.com/feeds/videos.xml?channel_id="
FEED_LINK = re.compile(r'<link[^>]+type="application/(?:rss|atom)\+xml"[^>]*>', re.I)
SOURCES_YAML = Path(__file__).resolve().parent.parent / "sources.yaml"


@dataclass
class Source:
    category: str
    sub: str
    name: str
    url: str
    kind: str = "rss"
    user: bool = False
    extra: dict = field(default_factory=dict)


def kind_of(url: str) -> str:
    if url == "hn":
        return "hn"
    if "huggingface.co/api/daily_papers" in url:
        return "hfpapers"
    if "known_exploited_vulnerabilities.json" in url:
        return "kev"
    return "yt" if "youtube.com/feeds" in url else "rss"


def builtin_sources() -> list[Source]:
    out = []
    for cat, subs in yaml.safe_load(SOURCES_YAML.read_text(encoding="utf-8")).items():
        for sub, lst in subs.items():
            for s in lst:
                url = YT + s["youtube"] if s.get("youtube") else s["url"]
                out.append(Source(cat, sub, s["name"], url, s.get("kind") or kind_of(url)))
    return out


def get(url: str, tries: int = 4, headers: dict | None = None, data: bytes | None = None) -> bytes:
    """GET (or POST with data), retrying 429/5xx — YouTube feeds answer 503 at random."""
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, **(headers or {})})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == tries - 1:
                raise
            time.sleep(1.5 * (i + 1))
    raise RuntimeError("unreachable")


def parse_date(s: str | None) -> datetime | None:
    if not s:
        return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def clean(t: str | None, n: int = 300) -> str:
    t = unescape(re.sub(r"<[^>]+>", " ", t or ""))
    return re.sub(r"\s+", " ", t).strip()[:n]


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_feed(raw: bytes) -> list[dict]:
    out = []
    for el in ET.fromstring(raw).iter():
        if _local(el.tag) not in ("item", "entry"):
            continue
        f: dict = {}
        for c in el:
            k = _local(c.tag)
            if k == "link":
                href = c.get("href")
                if href and c.get("rel") in (None, "alternate"):
                    f.setdefault("link", href)
                elif c.text and c.text.strip():
                    f.setdefault("link", c.text.strip())
            elif k == "group":  # YouTube media:group -> description
                for g in c:
                    if _local(g.tag) == "description":
                        f.setdefault("summary", g.text)
            elif k in ("title", "description", "summary", "content", "encoded"):
                f.setdefault("title" if k == "title" else "summary", c.text)
            elif k in ("pubDate", "published", "updated", "date"):
                f.setdefault("date", c.text)
        out.append(f)
    return out


def _hn() -> list[dict]:
    items = []
    for i in json.loads(get("https://hacker-news.firebaseio.com/v0/topstories.json"))[:30]:
        s = json.loads(get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json"))
        if s.get("score", 0) >= 200:
            disc = f"https://news.ycombinator.com/item?id={i}"
            items.append({"title": s.get("title"), "link": s.get("url") or disc, "discussion": disc,
                          "date": datetime.fromtimestamp(s["time"], timezone.utc).isoformat(),
                          "summary": f"{s.get('score')} points, {s.get('descendants', 0)} comments"})
    return items


def _hfpapers(url: str) -> list[dict]:
    out = []
    for p in json.loads(get(url))[:15]:
        pp = p.get("paper", {})
        out.append({"title": pp.get("title"), "link": f"https://huggingface.co/papers/{pp.get('id')}",
                    "date": p.get("publishedAt"), "summary": pp.get("summary"), "upvotes": pp.get("upvotes")})
    return out


def _kev(url: str) -> list[dict]:
    return [{"title": f"{v['cveID']} — {v['vendorProject']} {v['product']}: {v['vulnerabilityName']}",
             "link": f"https://nvd.nist.gov/vuln/detail/{v['cveID']}", "date": v["dateAdded"] + "T00:00:00+00:00",
             "summary": v.get("shortDescription"), "ransomware": v.get("knownRansomwareCampaignUse")}
            for v in json.loads(get(url))["vulnerabilities"]]


_reddit_token: dict = {}


def _reddit(src: Source) -> list[dict]:
    """Official API, app-only OAuth (client_credentials). Anonymous .rss/.json are refused."""
    cid, secret = src.extra["app"]
    if not _reddit_token:
        auth = base64.b64encode(f"{cid}:{secret}".encode()).decode()
        tok = json.loads(get("https://www.reddit.com/api/v1/access_token", data=b"grant_type=client_credentials",
                             headers={"Authorization": f"Basic {auth}", "User-Agent": REDDIT_UA}))
        _reddit_token["v"] = tok["access_token"]
    sort = src.extra.get("sort", "top")
    q = "?t=day&limit=50" if sort == "top" else "?limit=50"
    data = json.loads(get(f"https://oauth.reddit.com/r/{src.extra['sub']}/{sort}{q}",
                          headers={"Authorization": f"bearer {_reddit_token['v']}", "User-Agent": REDDIT_UA}))
    flair = (src.extra.get("flair") or "").lower()
    out = []
    for ch in data["data"]["children"]:
        p = ch["data"]
        if flair and (p.get("link_flair_text") or "").lower() != flair:
            continue
        disc = "https://www.reddit.com" + p["permalink"]
        out.append({"title": p["title"], "link": disc, "discussion": disc,
                    "date": datetime.fromtimestamp(p["created_utc"], timezone.utc).isoformat(),
                    "summary": f"{p.get('score', 0)} points, {p.get('num_comments', 0)} comments. {p.get('selftext', '')}"})
    return out


def fetch_one(src: Source, since: datetime, shorts: bool) -> dict:
    t0 = time.time()
    base = {"category": src.category, "sub": src.sub, "source": src.name, "kind": src.kind}
    if src.user:
        base["user"] = True
    try:
        items = {"hn": _hn, "reddit": lambda: _reddit(src)}.get(src.kind, lambda: None)()
        if items is None:
            items = _hfpapers(src.url) if src.kind == "hfpapers" else _kev(src.url) if src.kind == "kev" else parse_feed(get(src.url))
        kept = []
        for it in items:
            d = parse_date(it.get("date"))
            if "/shorts/" in (it.get("link") or "") and not shorts:
                continue
            if d and d >= since:
                it.update(date=d.isoformat(), title=clean(it.get("title"), 200), summary=clean(it.get("summary")))
                kept.append(it)
        return {**base, "ok": True, "total": len(items), "items": kept, "ms": int((time.time() - t0) * 1000)}
    except Exception as e:  # noqa: BLE001
        return {**base, "ok": False, "error": f"{type(e).__name__}: {e}"[:200], "items": [],
                "ms": int((time.time() - t0) * 1000)}


def _split_path(name: str) -> tuple[str, str, str]:
    """"[cat/sub:] Name" -> (cat, sub, name)."""
    if ":" in name and not name.strip().startswith("r/"):
        path, name = name.split(":", 1)
        cat, _, sub = path.strip().partition("/")
        return cat, sub or cat, name.strip()
    return "unsorted", "unsorted", name.strip()


def resolve(url: str) -> str:
    """Feed URL as is; a page (website, YouTube @handle) -> its advertised RSS/Atom feed."""
    raw = get(url)
    head = raw[:600].lstrip().lower()
    if head.startswith(b"<?xml") or b"<rss" in head or b"<feed" in head:
        return url
    m = FEED_LINK.search(raw.decode("utf-8", "replace"))
    if not m:
        raise ValueError(f"no RSS/Atom feed advertised on {url}")
    return urllib.parse.urljoin(url, unescape(re.search(r'href="([^"]+)"', m.group(0)).group(1)))


def user_sources(entries: list[str]) -> tuple[list[Source], list[dict]]:
    out, errors = [], []
    for entry in entries:
        name, _, url = entry.partition("=")
        cat, sub, name = _split_path(name)
        try:
            feed = resolve(url.strip())
            out.append(Source(cat, sub, name, feed, kind_of(feed), user=True))
        except Exception as e:  # noqa: BLE001
            hint = " — YouTube may block this host: use the channel feed url (…/feeds/videos.xml?channel_id=UC…)" \
                if "youtube.com/@" in url else ""
            errors.append({"category": cat, "sub": sub, "source": name, "kind": "user", "ok": False, "user": True,
                           "error": f"{type(e).__name__}: {e}"[:200] + hint, "items": [], "ms": 0})
    return out, errors


def reddit_sources(entries: list[str], app: tuple[str, str]) -> tuple[list[Source], list[dict]]:
    """"[cat/sub:] r/Name [flair:X] [top|hot|new]" entries."""
    out, errors = [], []
    for entry in entries:
        path, sep, rest = entry.partition(":") if re.match(r"^[\w-]+(/[\w-]+)?:\s*r/", entry) else ("", "", entry)
        cat, _, sub = path.partition("/") if sep else ("unsorted", "", "unsorted")
        words = rest.split()
        sr = words[0].removeprefix("r/") if words else ""
        flair = next((w.split(":", 1)[1] for w in words[1:] if w.startswith("flair:")), "")
        sort = next((w for w in words[1:] if w in ("top", "hot", "new")), "top")
        name = f"r/{sr}" + (f" · {flair}" if flair else "")
        if not all(app):
            errors.append({"category": cat, "sub": sub or cat, "source": name, "kind": "reddit", "ok": False, "user": True,
                           "error": "REDDIT_CLIENT_ID / REDDIT_CLIENT_SECRET missing in .env", "items": [], "ms": 0})
            continue
        out.append(Source(cat, sub or cat, name, f"https://www.reddit.com/r/{sr}", "reddit", True,
                          {"sub": sr, "flair": flair, "sort": sort, "app": app}))
    return out, errors


def fetch_all(env, hours: int) -> dict:
    t0 = time.time()
    now = datetime.now(timezone.utc)
    since = now - timedelta(hours=hours)
    drop = env.sources_remove()
    builtin = builtin_sources()
    kept = [s for s in builtin if s.name.lower() not in drop and s.url.lower() not in drop]
    added, err1 = user_sources(env.sources_add())
    reddit, err2 = reddit_sources(env.reddit(), env.reddit_app())
    with ThreadPoolExecutor(16) as ex:
        res = list(ex.map(lambda s: fetch_one(s, since, env.include_shorts()), kept + added + reddit))
    return {"generated_at": now.isoformat(), "since": since.isoformat(), "hours": hours,
            "fetch_seconds": round(time.time() - t0, 1), "removed": [s.name for s in builtin if s not in kept],
            "sources": res + err1 + err2}


def refetch_failed(env, raw: dict) -> list[str]:
    """Retry the failed sources of a raw.json in place; returns the names fixed."""
    since = datetime.fromisoformat(raw["since"])
    by_name = {s.name: s for s in builtin_sources()}
    added, _ = user_sources(env.sources_add())
    reddit, _ = reddit_sources(env.reddit(), env.reddit_app())
    by_name.update({s.name: s for s in added + reddit})
    fixed = []
    for i, r in enumerate(raw["sources"]):
        if not r["ok"] and r["source"] in by_name:
            new = fetch_one(by_name[r["source"]], since, env.include_shorts())
            if new["ok"]:
                raw["sources"][i] = new
                fixed.append(r["source"])
    return fixed
