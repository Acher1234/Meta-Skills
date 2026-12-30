#!/usr/bin/env python3
"""daily-news CLI — collect the day's news, check the agent's report, render HTML + Markdown.

Subcommands (JSON on stdout, logs on stderr). A run lives in <OUTPUT_DIR>/<date>/:
  fetch    pull every source -> raw.json, focus.json, digest.txt (what the agent curates from)
  retry    re-fetch the sources that failed in raw.json
  ui       write ui.json, the primary language labels (input for translations)
  check    resolve ["Source", i] refs to URLs in report*.json, then list problems
  render   report.json (+ report.<lang>.json) -> report[.<lang>].html / .md
  usage    tokens + API-equivalent cost of the Claude Code session -> metrics.json
  models   list | add | remove — AI models followed for 3 days after release
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from skill_env import ENV  # noqa: E402

import digest as dg  # noqa: E402
import feeds  # noqa: E402
import render as rd  # noqa: E402
import report as rp  # noqa: E402


def emit(payload: dict) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=1))


def run_dir(day: str | None) -> Path:
    p = ENV.output_dir() / (day or date.today().isoformat())
    p.mkdir(parents=True, exist_ok=True)
    return p


def _read(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _write(p: Path, data: dict) -> None:
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def _post_fetch(run: Path, raw: dict) -> dict:
    """Write raw / focus / digest and summarise the run for the agent."""
    day = date.fromisoformat(run.name)
    models = dg.models_list(ENV.state_dir(), day)
    fo = dg.focus(raw, ENV.focus())
    _write(run / "raw.json", raw)
    _write(run / "focus.json", fo)
    (run / "digest.txt").write_text(dg.digest(raw, fo, models), encoding="utf-8")
    src = raw["sources"]
    return {"dir": str(run), "langs": ENV.langs(), "sources": len(src), "ok": sum(s["ok"] for s in src),
            "items": sum(len(s["items"]) for s in src), "fetch_seconds": raw["fetch_seconds"],
            "failed": {s["source"]: s.get("error", "") for s in src if not s["ok"]},
            "removed": raw["removed"], "focus": {t["topic"]: len(t["items"]) for t in fo["topics"]},
            "models": [{k: m[k] for k in ("id", "name", "maker", "day")} for m in models],
            "digest": str(run / "digest.txt")}


def cmd_fetch(a: argparse.Namespace) -> None:
    run = run_dir(a.date)
    start = run / "start"
    if not start.exists():
        start.write_text(datetime.now(timezone.utc).isoformat())
    emit(_post_fetch(run, feeds.fetch_all(ENV, a.hours)))


def cmd_retry(a: argparse.Namespace) -> None:
    run = run_dir(a.date)
    raw = _read(run / "raw.json")
    fixed = feeds.refetch_failed(ENV, raw)
    emit({"fixed": fixed, **_post_fetch(run, raw)})


def cmd_ui(a: argparse.Namespace) -> None:
    run = run_dir(a.date)
    lang = a.lang or ENV.langs()[0]
    _write(run / "ui.json", rd.load_ui(lang))
    emit({"ui": str(run / "ui.json"), "lang": lang})


def cmd_check(a: argparse.Namespace) -> None:
    run = run_dir(a.date)
    raw = _read(run / "raw.json")
    langs = ENV.langs()
    out, primary = {}, None
    for i, lang in enumerate(langs):
        p = run / ("report.json" if i == 0 else f"report.{lang}.json")
        if not p.exists():
            out[p.name] = ["missing"]
            continue
        rep = _read(p)
        errs = rp.resolve_sources(rep, raw)
        _write(p, rep)
        errs += rp.check(rep, primary)
        if i == 0:
            primary = rep
        out[p.name] = errs
    emit({"ok": not any(out.values()), "problems": out})


def cmd_render(a: argparse.Namespace) -> None:
    emit(rd.render_dir(run_dir(a.date), ENV.langs(), full=a.full))


def cmd_usage(a: argparse.Namespace) -> None:
    import usage

    run = run_dir(a.date)
    since = a.since or (run / "start").read_text().strip()
    met = usage.usage(Path(a.session).expanduser(), since)
    _write(run / "metrics.json", met)
    emit({k: met[k] for k in ("cost_usd", "calls", "models", "seconds", "input_total", "output", "logs")})


def cmd_models(a: argparse.Namespace) -> None:
    st = ENV.state_dir()
    if a.action == "add":
        if not (a.id and a.name and a.maker):
            raise SystemExit("models add needs --id --name --maker")
        emit({"added": dg.models_add(st, a.id, a.name, a.maker, a.released or date.today().isoformat())})
    elif a.action == "remove":
        emit({"removed": dg.models_remove(st, a.id or "")})
    else:
        emit({"models": dg.models_list(st, date.fromisoformat(a.date) if a.date else date.today())})


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    def sub(name: str, fn, help_: str) -> argparse.ArgumentParser:
        p = sp.add_parser(name, help=help_)
        p.add_argument("--date", help="run date YYYY-MM-DD (default: today)")
        p.set_defaults(fn=fn)
        return p

    sub("fetch", cmd_fetch, "pull every source").add_argument("--hours", type=int, default=24)
    sub("retry", cmd_retry, "re-fetch failed sources")
    sub("ui", cmd_ui, "write ui.json").add_argument("--lang")
    sub("check", cmd_check, "resolve refs and validate report*.json")
    sub("render", cmd_render, "write HTML + Markdown").add_argument(
        "--full", action="store_true", help="add the cost section, language switcher and removed sources")
    p = sub("usage", cmd_usage, "session cost -> metrics.json")
    p.add_argument("--session", required=True, help="Claude Code session log (~/.claude/projects/<dir>/<id>.jsonl)")
    p.add_argument("--since", help="ISO start (default: the run's start file)")
    p = sub("models", cmd_models, "3-day model follow-up")
    p.add_argument("action", choices=("list", "add", "remove"), nargs="?", default="list")
    for f in ("--id", "--name", "--maker", "--released"):
        p.add_argument(f)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
