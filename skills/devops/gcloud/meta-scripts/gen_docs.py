"""Regenerate gcloud/docs/ (groups catalog + one folder per GA command group) from the gcloud CLI tree.

Maintenance tool only — never run by the skill at use time. `docs/shared.md` and `docs/auth.md`
are hand-written and kept.

    gcloud meta cli-trees update --commands=gcloud --directory=/tmp/gcloud-tree
    ~/.meta-skills/.venv/bin/pip install -r ~/.meta-skills/devops/requirements.txt   # tiktoken
    ~/.meta-skills/.venv/bin/python meta-scripts/gen_docs.py --tree /tmp/gcloud-tree/gcloud.json
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

import tiktoken

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
KEEP = {"shared.md", "auth.md"}
BUDGET = 1900  # AGENTS.md caps agent-read files at 2000 tokens; keep a margin
MAX_FLAGS = 20
MAX_KEY_FLAGS = 5
READ_TYPES = {"DescribeCommand", "ListCommand"}
READ_VERB = re.compile(r"^(describe|list|get|show|print|read|tail|search|lint|validate|check|test-iam-permissions|"
                       r"query|lookup|explain|info|version|status|diff|export|help|wait|logs|search-.*|list-.*|"
                       r"get-.*|describe-.*|print-.*|analyze.*|troubleshoot|simulate|preview|watch|stream|browse)$")
_ENC = tiktoken.get_encoding("cl100k_base")


def tokens(text: str) -> int:
    return len(_ENC.encode(text))


def visible(node: dict) -> bool:
    return node.get("release") == "GA" and not node.get("is_hidden")


def one_line(text: str, limit: int = 160) -> str:
    text = re.sub(r"``(.+?)''", r"`\1`", text or "")
    text = re.sub(r"\n\+\n", " ", text)
    text = re.sub(r"\*(--?[\w-]+)\*", r"`\1`", text)
    text = re.sub(r"\s+", " ", text).strip().replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1].rsplit(" ", 1)[0] + "…"


def is_write(node: dict) -> bool:
    return node.get("command_type") not in READ_TYPES and not READ_VERB.match(node["name"])


def flag_text(flag: dict) -> str:
    nargs, value = flag.get("nargs"), flag.get("value") or ""
    return flag["name"] if nargs == "0" or not value else f"{flag['name']}={value}"


def required_args(arg: dict | int, flags: list, top: bool = True) -> list[str]:
    """Required flags / flag groups from the constraints tree, rendered for a synopsis."""
    if isinstance(arg, int):
        if arg < 0:
            return []
        flag = flags[arg]
        return [flag_text(flag)] if flag.get("is_required") and not flag.get("is_hidden") else []
    if arg.get("is_positional") or arg.get("is_hidden"):
        return []
    if not arg.get("is_group"):
        return [flag_text(arg)] if arg.get("is_required") and arg.get("name", "").startswith("-") else []
    children = arg.get("arguments", [])
    if arg.get("is_required") and arg.get("is_mutex"):
        names = [flag_text(flags[c]) if isinstance(c, int) and c >= 0 else c.get("name", "")
                 for c in children if isinstance(c, int) and c >= 0 or isinstance(c, dict) and not c.get("is_group")]
        names = [n for n in names if n.startswith("-")]
        return [f"({' \\| '.join(names[:4])}{' \\| …' if len(names) > 4 else ''})"] if names else []
    if not arg.get("is_required") and not top:
        return []
    return [r for c in children for r in required_args(c, flags, top=False)]


def synopsis(node: dict, flags: list) -> str:
    parts = ["gcloud", *node["path"][1:]]
    for pos in node.get("positionals", []):
        if pos.get("is_hidden"):
            continue
        value = pos.get("value") or pos.get("name", "").upper()
        nargs = pos.get("nargs")
        value += " …" if nargs in ("+", "*") else ""
        parts.append(f"[{value}]" if nargs in ("?", "*") else value)
    parts += required_args(node.get("constraints", {}), flags)
    return " ".join(parts)


def examples(node: dict, limit: int = 2) -> list[str]:
    text = (node.get("sections") or {}).get("EXAMPLES", "")
    found = re.findall(r"^\s*\$ (gcloud .+(?:\n\s{4,}\S.*)*)", text, re.M)
    return [sanitize(re.sub(r"\s*\\\n\s*|\n\s+", " ", e).strip()) for e in found[:limit]]


def sanitize(example: str) -> str:
    """Sample keys / ids in gcloud examples → placeholders (keeps gitleaks quiet, reads as 'replace me')."""
    example = re.sub(r"\b[0-9a-f]{32,}\b", "KEY_FINGERPRINT", example)
    return re.sub(r"\b(organizations|folders)/\d+", lambda m: f"{m.group(1)}/{m.group(1)[:-1].upper()}_ID", example)


LOCATION_FLAGS = ("--region", "--zone", "--location")
DERIVED = re.compile(r"^--(clear|remove|update|add|no)-")


def own_flags(node: dict, flags: list) -> list[dict]:
    return [flags[i] for n, i in sorted(node.get("flags", {}).items())
            if n.startswith("--") and not flags[i].get("is_global") and not flags[i].get("is_hidden")]


def command_block(node: dict, flags: list) -> str:
    """Capsule, synopsis + official examples, key flags (required / used in examples) described, others named."""
    shown = examples(node)
    lines = [f"### `{node['name']}`" + ("  ⚠️ write" if is_write(node) else ""), "",
             one_line(node.get("capsule", ""), 300), "", "```bash", synopsis(node, flags), *shown, "```"]
    mine = own_flags(node, flags)
    used = " ".join(shown)
    required = set(re.findall(r"--[\w-]+", " ".join(required_args(node.get("constraints", {}), flags))))
    key = sorted((f for f in mine if f["name"] in required or f["name"] in LOCATION_FLAGS
                  or re.search(re.escape(f["name"]) + r"(?![\w-])", used)),
                 key=lambda f: (f["name"] not in required, f["name"] not in LOCATION_FLAGS, used.find(f["name"])))
    if key:
        lines += [""] + [f"- `{flag_text(f)}`: {one_line(f.get('description', ''), 80)}" for f in key[:MAX_KEY_FLAGS]]
    rest = [f["name"] for f in mine if f not in key[:MAX_KEY_FLAGS]]
    base = [n for n in rest if not DERIVED.match(n)]
    if rest:
        more = len(rest) - min(len(base), MAX_FLAGS)
        tail = f" (+{more} more: `--help`)" if more else ""
        lines += ["", "Flags: " + ", ".join(f"`{n}`" for n in base[:MAX_FLAGS]) + tail]
    return "\n".join(lines) + "\n"


def children(node: dict) -> tuple[list[dict], list[dict]]:
    groups, commands = [], []
    for name in sorted(node.get("commands", {})):
        child = node["commands"][name]
        if visible(child):
            (groups if child.get("is_group") else commands).append(child)
    return groups, commands


def count(node: dict) -> int:
    groups, commands = children(node)
    return len(commands) + sum(count(g) for g in groups)


def file_name(path: list[str]) -> str:
    return ".".join(path[2:]) or path[1]


def header(node: dict, back: str) -> list[str]:
    cmd = " ".join(["gcloud", *node["path"][1:]])
    return [f"# `{cmd}`", "", f"{one_line(node.get('capsule', ''), 200)} Back to {back}.", ""]


def write_commands(out: Path, node: dict, commands: list[dict], flags: list) -> list[str]:
    """One file per group's commands; above the budget → index + one file per command."""
    name = file_name(node["path"])
    back = "[index](index.md)"
    blocks = {c["name"]: command_block(c, flags) for c in commands}
    whole = "\n".join(header(node, back) + list(blocks.values()))
    if tokens(whole) <= BUDGET:
        (out / f"{name}.md").write_text(whole)
        return [name]
    sub = out / name
    sub.mkdir(parents=True, exist_ok=True)
    rows = ["| Command | Write | Summary |", "|---|---|---|"]
    for c in commands:
        rows.append(f"| [`{c['name']}`]({name}/{c['name']}.md) | {'⚠️' if is_write(c) else ''} | "
                    f"{one_line(c.get('capsule', ''), 110)} |")
        (sub / f"{c['name']}.md").write_text("\n".join(
            header(node, f"[{name}](../{name}.md)") + [blocks[c["name"]]]))
    (out / f"{name}.md").write_text("\n".join(header(node, back) + rows) + "\n")
    return [name]


def gen_group(top: dict, flags: list) -> dict:
    out = DOCS / top["name"]
    out.mkdir(parents=True, exist_ok=True)
    files: list[tuple[dict, list[dict]]] = []

    def walk(node: dict) -> None:
        groups, commands = children(node)
        if commands:
            files.append((node, commands))
        for g in groups:
            walk(g)

    walk(top)
    rows = ["| File | Commands | What |", "|---|---|---|"]
    for node, commands in files:
        name = write_commands(out, node, commands, flags)[0]
        names = ", ".join(c["name"] for c in commands[:6]) + (", …" if len(commands) > 6 else "")
        label = " ".join(node["path"][2:]) or "(group commands)"
        rows.append(f"| [`{label}`]({name}.md) | {names} | {one_line(node.get('capsule', ''), 90)} |")
    desc = one_line((top.get("sections") or {}).get("DESCRIPTION", "") or top.get("capsule", ""), 400)
    intro = [desc, "", f"{count(top)} GA commands. Open the file for the resource you need. Back to "
             f"[groups](../groups.md). Preview features: `gcloud beta {top['name']} …` / `gcloud alpha …`."]
    write_split(out, "index", f"`gcloud {top['name']}`", intro, rows[:2], rows[2:])
    return {"group": top["name"], "commands": count(top), "files": len(files)}


def write_split(out: Path, stem: str, title: str, intro: list[str], head: list[str], rows: list[str]) -> None:
    """One table file, or `<stem>.md` listing `<stem>-N.md` parts when it exceeds the budget."""
    whole = "\n".join([f"# {title}", "", *intro, "", *head, *rows, ""])
    if tokens(whole) <= BUDGET:
        (out / f"{stem}.md").write_text(whole)
        return
    parts, current = [], []
    for row in rows:
        if current and tokens("\n".join(head + current + [row])) > BUDGET - 150:
            parts.append(current)
            current = []
        current.append(row)
    parts.append(current)
    links = []
    for n, part in enumerate(parts, 1):
        first, last = (re.match(r"^\| \[`([^`]+)`", r).group(1) for r in (part[0], part[-1]))
        links.append(f"- [`{stem}-{n}.md`]({stem}-{n}.md): `{first}` … `{last}`")
        (out / f"{stem}-{n}.md").write_text("\n".join([f"# {title} ({first} … {last})", "",
                                                        f"Back to [{stem}]({stem}.md).", "", *head, *part, ""]))
    (out / f"{stem}.md").write_text("\n".join([f"# {title}", "", *intro, "", *links, ""]))


def gen_catalog(tops: list[dict]) -> None:
    rows = [f"| [`{t['name']}`]({t['name']}/index.md) | {one_line(t.get('capsule', ''), 70)} |" for t in tops]
    write_split(DOCS, "groups", "gcloud groups",
                ["Every GA `gcloud` group → `<group>/index.md`. Rules: [shared](shared.md), sign-in: [auth](auth.md)."],
                ["| Group | What |", "|---|---|"], rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate gcloud docs from `gcloud meta cli-trees update` JSON.")
    parser.add_argument("--tree", type=Path, required=True, help="gcloud.json from gcloud meta cli-trees update")
    args = parser.parse_args()
    tree = json.loads(args.tree.read_text())
    flags = tree["SERIALIZED_FLAG_LIST"]
    for child in DOCS.iterdir() if DOCS.exists() else []:
        if child.name not in KEEP:
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    DOCS.mkdir(exist_ok=True)
    tops = [n for _, n in sorted(tree["commands"].items()) if visible(n) and n.get("is_group") and count(n)]
    stats = [gen_group(t, flags) for t in tops]
    gen_catalog(tops)
    over = [str(p.relative_to(ROOT)) for p in DOCS.rglob("*.md") if tokens(p.read_text()) > 2000]
    print(json.dumps({"gcloud": tree.get("CLI_VERSION"), "groups": len(stats),
                      "commands": sum(s["commands"] for s in stats), "files": sum(1 for _ in DOCS.rglob("*.md")),
                      "over_2000": over[:20]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
