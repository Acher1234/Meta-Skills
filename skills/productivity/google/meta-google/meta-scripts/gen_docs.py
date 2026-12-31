"""Regenerate meta-google/docs/<service>/ from Google Discovery documents + upstream gws helper skills.

Maintenance tool only — never run by the skill at use time. `docs/shared.md` is hand-written and kept.

    git clone --depth 1 https://github.com/googleworkspace/cli /tmp/gws-cli
    ~/.meta-skills/.venv/bin/pip install -r ~/.meta-skills/devops/requirements.txt   # tiktoken
    ~/.meta-skills/.venv/bin/python meta-scripts/gen_docs.py --upstream /tmp/gws-cli [--check]

`--check` runs every generated raw command through `gws … --dry-run` (gws on PATH, no auth needed).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

import tiktoken

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_docs_services import SERVICES  # noqa: E402

DOCS = Path(__file__).resolve().parent.parent / "docs"
BUDGET = 1900  # AGENTS.md caps agent-read files at 2000 tokens; keep a margin
WRITE_HTTP = {"POST", "PUT", "PATCH", "DELETE"}
READ_POST = {"query", "batchGet", "search", "searchContacts", "searchDirectoryPeople", "getBatchGet",
             "batchGetByDataFilter", "sanitizeUserPrompt", "sanitizeModelResponse", "getThumbnail"}
READ_HELPERS = {"triage", "read", "agenda", "standup-report", "meeting-prep", "weekly-digest",
                "sanitize-prompt", "sanitize-response"}
CAUTION = "> [!CAUTION]\n> This is a **write** command — confirm with the user before executing.\n\n"
_ENC = tiktoken.get_encoding("cl100k_base")


def tokens(text: str) -> int:
    return len(_ENC.encode(text))


def snake_upper(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).upper()


def singular(name: str) -> str:
    return re.sub(r"ies$", "y", name) if name.endswith("ies") else re.sub(r"s$", "", name)


def clean(text: str, limit: int = 220, enough: int = 25) -> str:
    """Whole sentences of a Discovery description until past `enough` chars, within limit."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text or "")
    text = re.sub(r"\s+", " ", text).strip().replace("|", "\\|")
    out = ""
    for sentence in re.findall(r".+?(?:[.!?](?=\s|$)|$)", text):
        if len(out) > enough or len(out) + len(sentence) > limit:
            break
        out += sentence
    if out.strip():
        return out.strip()
    return text[: limit - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def fetch_discovery(stem: str, cache: Path) -> dict:
    """Same lookup as gws: standard Discovery URL, then the $discovery fallback."""
    target = cache / f"{stem}.json"
    if not target.exists():
        api, version = stem.split("_", 1)
        urls = [f"https://www.googleapis.com/discovery/v1/apis/{api}/{version}/rest",
                f"https://{api}.googleapis.com/$discovery/rest?version={version}"]
        for url in urls:
            try:
                with urllib.request.urlopen(url, timeout=30) as resp:
                    target.write_bytes(resp.read())
                break
            except urllib.error.HTTPError:
                continue
        else:
            raise SystemExit(f"Discovery document not found: {stem}")
    return json.loads(target.read_text())


def placeholder(alias: str, name: str, param: dict, path: list[str]) -> object:
    """Readable example value for a required parameter."""
    if name == "id" and path:
        return snake_upper(singular(path[-1])) + "_ID"
    fixed = {"calendarId": "primary", "tasklist": "@default"}
    if name == "userId" and alias == "gmail":
        return "me"
    if name in fixed:
        return fixed[name]
    pattern = param.get("pattern")
    if pattern:
        parts = re.sub(r"\[\^/\]\+|\[\^/\]\*|\.\*|\.\+", "\0", pattern.strip("^$")).split("/")
        return "/".join(snake_upper(singular(parts[i - 1] if i else name)) + "_ID" if seg == "\0" else seg
                        for i, seg in enumerate(parts))
    if param.get("type") == "integer":
        return 10
    if param.get("type") == "boolean":
        return True
    return snake_upper(name)


def ordered_params(method: dict) -> list[tuple[str, dict]]:
    params = method.get("parameters", {})
    order = method.get("parameterOrder", [])
    return [(k, params[k]) for k in order + sorted(k for k in params if k not in order) if k in params]


def is_write(name: str, method: dict) -> bool:
    return method.get("httpMethod") in WRITE_HTTP and name not in READ_POST


SKIP_FIELDS = {"kind", "etag", "selfLink"}
FIRST_FIELDS = ["raw", "name", "title", "summary", "displayName", "text", "description", "start", "end",
                "values", "requests", "role", "type", "emailAddress", "address", "query"]
SERVER_FIELDS = re.compile(r"^(id|.*Id|sizeEstimate|internalDate|.*(Create|Update|Creation|Modified)Time|"
                           r"(create|update|creation|modified)Time|version|revision.*)$")


def ranked(props: dict, write: bool) -> list:
    keys = [k for k in props if k not in SKIP_FIELDS]
    if write:
        keys = [k for k in keys if not (props[k].get("readOnly") or SERVER_FIELDS.match(k)
                                        or (props[k].get("description") or "").startswith("Output only"))]
    if "dateTime" in keys and "date" in keys:
        keys.remove("date")
    first = FIRST_FIELDS if write else ["id", *FIRST_FIELDS]
    return sorted(keys, key=lambda k: first.index(k) if k in first else len(first))


def example(schemas: dict, node: dict, write: bool = False, depth: int = 0):
    """Small JSON example of a Discovery schema: few keys, shallow, one array item."""
    if "$ref" in node:
        node = schemas.get(node["$ref"], {})
    kind = node.get("type")
    if kind == "array":
        return [example(schemas, node.get("items", {}), write, depth)]
    if kind == "object" or "properties" in node:
        if depth >= 2:
            return {}
        out = {}
        props = node.get("properties", {})
        for key in ranked(props, write):
            value = example(schemas, props[key], write, depth + 1)
            if value not in ({}, [{}], [[{}]]):
                out[key] = value
            if len(out) == (3 if depth else 5):
                break
        return out
    if node.get("enum"):
        return next((e for e in node["enum"] if "UNSPECIFIED" not in e), node["enum"][0])
    if kind == "boolean":
        return True
    if kind in ("integer", "number"):
        return 1
    if node.get("format") in ("int64", "uint64"):
        return "1"
    fmt = node.get("format")
    if fmt == "date-time" or fmt == "google-datetime":
        return "2026-01-01T09:00:00Z"
    if fmt == "date":
        return "2026-01-01"
    return "…"


def compact(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def method_block(alias: str, path: list[str], name: str, method: dict, schemas: dict) -> str:
    """Markdown section for one API method: example command, example output, params table."""
    required = {k: placeholder(alias, k, p, path) for k, p in ordered_params(method) if p.get("required")}
    cmd = f"gws {alias} {' '.join(path)} {name}"
    if required:
        cmd += f" --params '{json.dumps(required)}'"
    body = method.get("request")
    if body:
        cmd += f" --json '{compact(example(schemas, body, write=True))}'"
    if method.get("supportsMediaUpload"):
        cmd += " [--upload FILE]"
    lines = [f"### `{name}`" + ("  ⚠️ write" if is_write(name, method) else ""), "",
             clean(method.get("description", ""), 400, 400), "", "```bash", cmd, "```", ""]
    if method.get("response"):
        lines.append(f"- Output: `{compact(example(schemas, method['response']))}`")
    params = ordered_params(method)
    if any(k == "pageToken" for k, _ in params):
        lines.append("- Paginated: add `--page-all` (NDJSON, one page per line)")
    if method.get("supportsMediaDownload"):
        lines.append("- Binary content: add `\"alt\": \"media\"` and `-o FILE`")
    lines.append("")
    if params:
        lines += ["| Param | Type | Req | Description |", "|---|---|---|---|"]
        for key, p in params:
            desc = clean(p.get("description", ""))
            enum = p.get("enum")
            if enum and len(enum) <= 8:
                desc += " One of: " + ", ".join(f"`{e}`" for e in enum) + "."
            if "default" in p:
                desc += f" Default `{p['default']}`."
            kind = p.get("type", "") + ("[]" if p.get("repeated") else "")
            lines.append(f"| `{key}` | {kind} | {'✓' if p.get('required') else ''} | {desc} |")
        lines.append("")
    return "\n".join(lines)


def walk(resources: dict, prefix: list[str]):
    for name in sorted(resources):
        path = prefix + [name]
        yield path, resources[name]
        yield from walk(resources[name].get("resources", {}), path)


def helper_link(match: re.Match, alias: str) -> str:
    target = match.group(1)
    if target == "shared":
        return "../../shared.md"
    for s in SERVICES:
        other = s["alias"]
        if target == other:
            return "../index.md" if other == alias else f"../../{other}/index.md"
        if target.startswith(other + "-"):
            helper = target[len(other) + 1:]
            return f"{helper}.md" if other == alias else f"../../{other}/helpers/{helper}.md"
    return match.group(0)


def convert_helper(src: Path, alias: str) -> tuple[str, str, str, bool]:
    """Upstream gws-<alias>-<helper>/SKILL.md → (name, description, markdown body, is_write)."""
    raw = src.read_text()
    body = raw.split("---", 2)[2].lstrip("\n")
    desc = re.search(r'^description: "(.*)"$', raw, re.M).group(1).split(": ", 1)[-1]
    body = re.sub(r"^> \*\*PREREQUISITE:\*\*.*\n\n?", "", body, flags=re.M)
    body = re.sub(r"- \[gws-shared\]\([^)]*\) — Global flags and auth",
                  "- [shared](../../shared.md) — syntax, global flags, auth, safety rules", body)
    body = re.sub(r"\[gws-([a-z-]+)\]", r"[\1]", body)
    body = re.sub(r"\.\./gws-([a-z-]+)/SKILL\.md", lambda m: helper_link(m, alias), body)
    name = src.parent.name[len(f"gws-{alias}-"):]
    write = name not in READ_HELPERS
    if write and "write** command" not in body:
        body = body.replace("## See Also", CAUTION + "## See Also") if "## See Also" in body else body + "\n" + CAUTION
    return name, desc, body.rstrip() + "\n", write


def write_resource(out: Path, alias: str, title: str, version: str, path: list[str], methods: dict,
                   schemas: dict) -> str:
    """One file per resource; above the token budget → index + one file per method."""
    dotted = ".".join(path)
    fname = f"{dotted}.md"
    head = [f"# `gws {alias} {' '.join(path)}`", "",
            f"{title} API `{version}` — resource `{dotted}`. "
            f"Back to [{alias}](../index.md) · syntax and flags: [shared](../../shared.md).", "",
            "Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). "
            f"Full request/response schema: `gws schema {alias}.{dotted}.<method>`.", ""]
    table = ["| Method | Write | Summary |", "|---|---|---|"]
    names = sorted(methods)
    blocks = {m: method_block(alias, path, m, methods[m], schemas) for m in names}

    def rows(link) -> list[str]:
        return [f"| [`{m}`]({link(m)}) | {'⚠️' if is_write(m, methods[m]) else ''} | "
                f"{clean(methods[m].get('description', ''), 120)} |" for m in names]

    whole = "\n".join(head + table + rows(lambda m: f"#{m.lower()}")) + "\n\n" + "\n".join(blocks.values()).rstrip() + "\n"
    if tokens(whole) <= BUDGET:
        (out / fname).write_text(whole)
        return fname
    (out / dotted).mkdir(exist_ok=True)
    index = head + ["Split by method (one file each, too large for one file).", ""] + table + rows(lambda m: f"{dotted}/{m}.md")
    (out / fname).write_text("\n".join(index) + "\n")
    for m, block in blocks.items():
        text = (f"# `gws {alias} {' '.join(path)} {m}`\n\n{title} API `{version}`. Resource index: "
                f"[{dotted}](../{fname}) · syntax and flags: [shared](../../../shared.md).\n\n{block}")
        if tokens(text) > BUDGET:
            print(f"WARNING over budget: {alias} {dotted}.{m}", file=sys.stderr)
        (out / dotted / f"{m}.md").write_text(text)
    return fname


def gen_service(s: dict, upstream: Path, cache: Path) -> dict:
    alias, title = s["alias"], s["title"]
    out = DOCS / alias
    shutil.rmtree(out, ignore_errors=True)
    (out / "helpers").mkdir(parents=True)
    helpers = []
    for src in sorted(upstream.glob(f"skills/gws-{alias}-*/SKILL.md")):
        name, desc, body, write = convert_helper(src, alias)
        (out / "helpers" / f"{name}.md").write_text(body)
        helpers.append((name, desc, write))
    resources, n_methods, doc = [], 0, None
    if s["disc"] and s.get("api", True):
        doc = fetch_discovery(s["disc"], cache)
        (out / "api").mkdir()
        for path, res in walk(doc.get("resources", {}), []):
            methods = res.get("methods", {})
            if methods:
                fname = write_resource(out / "api", alias, title, doc["version"], path, methods, doc.get("schemas", {}))
                resources.append((path, fname, sorted(methods)))
                n_methods += len(methods)
    lines = [f"# {title} — `gws {alias}`", ""]
    if doc:
        lines += [f"API `{doc['name']}` `{doc['version']}` · {n_methods} methods in {len(resources)} resources"
                  f" · {len(helpers)} helpers · Discovery revision `{doc.get('revision')}`", ""]
    lines += [s["intro"], "", "Syntax, flags, auth and safety rules: [shared](../shared.md).", "", "## Common tasks", ""]
    for label, cmd in s["tasks"]:
        lines += [f"{label}:", "", "```bash", cmd, "```", ""]
    if s["notes"]:
        lines += ["## Good to know", ""] + [f"- {n}" for n in s["notes"]] + [""]
    if helpers:
        lines += ["## Helpers (`+` commands)", "", "Hand-written shortcuts, prefixed with `+`.", "",
                  "| Command | Write | What it does | Doc |", "|---|---|---|---|"]
        lines += [f"| `gws {alias} +{n}` | {'⚠️' if w else ''} | {d} | [helpers/{n}.md](helpers/{n}.md) |"
                  for n, d, w in helpers] + [""]
    if resources:
        lines += ["## API resources", "", "Every method of the API, one file per resource (params, body, scopes, example).", "",
                  "| Command prefix | Methods | Doc |", "|---|---|---|"]
        lines += [f"| `gws {alias} {' '.join(p)}` | {', '.join(f'`{m}`' for m in ms)} | [api/{f}](api/{f}) |"
                  for p, f, ms in resources] + [""]
    lines += ["## Inspect from the CLI", "", "```bash", f"gws {alias} --help                 # resources + helpers",
              f"gws {alias} <resource> --help      # methods of a resource"]
    if resources:
        p, _, ms = resources[0]
        lines.append(f"gws schema {alias}.{'.'.join(p)}.{ms[0]}   # params + body schema of one method")
    lines += ["```", ""]
    (out / "index.md").write_text("\n".join(lines))
    if not helpers and not resources:
        print(f"WARNING {alias}: no helpers and no API resources", file=sys.stderr)
    return {"alias": alias, "methods": n_methods, "helpers": len(helpers), "resources": len(resources)}


def check_commands() -> int:
    """Dry-run every raw `gws` command found in docs/ (helpers skipped: they may call the API)."""
    if not shutil.which("gws"):
        raise SystemExit("--check needs gws on PATH (npm init in the skill dir, then add node_modules/.bin)")
    cmds = set()
    for md in DOCS.rglob("*.md"):
        for block in re.findall(r"```bash\n(.*?)```", md.read_text(), re.S):
            cmds.update(line for line in block.splitlines() if line.startswith("gws ") and " +" not in line
                        and "--help" not in line and "<" not in line)
    env = {**os.environ, "GOOGLE_WORKSPACE_CLI_CONFIG_DIR": tempfile.mkdtemp(prefix="gws-check-")}
    failed = 0
    for cmd in sorted(cmds):
        run = cmd.replace("'{…}'", "'{}'").replace(" [--upload FILE]", "") + " --dry-run"
        result = subprocess.run(["bash", "-c", run], capture_output=True, text=True, env=env)
        if result.returncode:
            failed += 1
            print(f"FAIL {cmd}\n  {result.stdout.strip()[:300]}", file=sys.stderr)
    print(f"dry-run: {len(cmds) - failed} ok, {failed} failed")
    return 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate meta-google docs from Discovery + upstream gws skills.")
    parser.add_argument("--upstream", type=Path, required=True, help="clone of github.com/googleworkspace/cli")
    parser.add_argument("--cache", type=Path, help="directory for Discovery JSON (default: temp dir)")
    parser.add_argument("--check", action="store_true", help="dry-run every generated command with gws")
    args = parser.parse_args()
    if not (args.upstream / "skills").is_dir():
        raise SystemExit(f"{args.upstream} is not a googleworkspace/cli clone (no skills/)")
    cache = args.cache or Path(tempfile.mkdtemp(prefix="gws-discovery-"))
    cache.mkdir(parents=True, exist_ok=True)
    stats = [gen_service(s, args.upstream, cache) for s in SERVICES]
    for st in stats:
        print(json.dumps(st))
    print(f"total: {sum(s['methods'] for s in stats)} methods, {sum(s['helpers'] for s in stats)} helpers, "
          f"{sum(s['resources'] for s in stats)} resource files")
    return check_commands() if args.check else 0


if __name__ == "__main__":
    raise SystemExit(main())
