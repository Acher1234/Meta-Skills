"""Tokens and API-equivalent cost of one Claude Code session (+ its sub-agents) since a start time."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

# $ per million tokens: input, output, cache write 5m, cache write 1h, cache read (public API prices, 2026-11)
PRICES = {
    "claude-opus-5-5": (4.0, 20.0, 5.0, 8.0, 0.20),
    "claude-sonnet-5-5": (2.0, 10.0, 2.5, 4.0, 0.10),
    "claude-haiku-5-5": (0.10, 0.50, 0.125, 0.20, 0.01),
    "claude-fable-5-2": (8.0, 40.0, 10.0, 16.0, 0.20),
}
FIELDS = ("input", "output", "cache_write_5m", "cache_write_1h", "cache_read")


def _messages(path: Path, t0: datetime) -> dict[str, dict]:
    msgs: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        m = d.get("message") or {}
        u, ts = m.get("usage"), d.get("timestamp")
        if d.get("type") != "assistant" or not u or not ts:
            continue
        if datetime.fromisoformat(ts.replace("Z", "+00:00")) >= t0:
            msgs[m.get("id") or d.get("uuid")] = {"model": m.get("model"), "u": u}  # one line per block: keep last
    return msgs


def usage(session: Path, since: str) -> dict:
    """session = the main <id>.jsonl; sub-agent logs in <id>/subagents/agent-*.jsonl are added."""
    t0 = datetime.fromisoformat(since.replace("Z", "+00:00"))
    files = [session, *sorted((session.parent / session.stem / "subagents").glob("agent-*.jsonl"))]
    msgs: dict[str, dict] = {}
    for f in files:
        msgs.update(_messages(f, t0))
    tot: dict = {k: 0 for k in FIELDS} | {"calls": 0, "cost_usd": 0.0}
    models: dict[str, int] = {}
    for v in msgs.values():
        u, model = v["u"], v["model"]
        cc = u.get("cache_creation") or {}
        w5 = cc.get("ephemeral_5m_input_tokens", 0)
        w1 = cc.get("ephemeral_1h_input_tokens", u.get("cache_creation_input_tokens", 0) - w5)
        row = (u.get("input_tokens", 0), u.get("output_tokens", 0), w5, w1, u.get("cache_read_input_tokens", 0))
        tot["calls"] += 1
        for k, x in zip(FIELDS, row):
            tot[k] += x
        tot["cost_usd"] += sum(a * b for a, b in zip(row, PRICES.get(model, PRICES["claude-opus-5-5"]))) / 1e6
        models[model] = models.get(model, 0) + 1
    now = datetime.now(timezone.utc)
    tot["cost_usd"] = round(tot["cost_usd"], 4)
    tot["input_total"] = tot["input"] + tot["cache_read"] + tot["cache_write_5m"] + tot["cache_write_1h"]
    tot |= {"models": models, "since": t0.isoformat(), "until": now.isoformat(),
            "seconds": int((now - t0).total_seconds()), "logs": len(files)}
    return tot
