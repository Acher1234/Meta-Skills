#!/usr/bin/env python3
"""Penpot Direct CLI — operate Penpot without an MCP server.

The CLI has two halves:
- local commands (overview/api-types/api-info) read bundled documentation;
- canvas commands ask the Python bridge to execute JavaScript in Penpot's
  browser plugin. Penpot itself and an open design remain necessary.
"""

from __future__ import annotations

import argparse
import asyncio
import base64
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
from typing import Any

import yaml

from direct_bridge import BridgeError, DirectBridge, request_control

SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_DIR / "data"
PLUGIN_DIR = SKILL_DIR / "plugin"
DEFAULT_CONTROL_PORT = 4404
MIME_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
}


def load_api_docs() -> dict[str, Any]:
    path = DATA_DIR / "api_types.yml"
    if not path.is_file():
        raise BridgeError(f"Bundled API documentation is missing: {path}")
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def find_api_type(docs: dict[str, Any], name: str) -> tuple[str, dict[str, Any]]:
    for type_name, data in docs.items():
        if type_name.lower() == name.lower():
            return type_name, data
    raise BridgeError(f"API type {name!r} not found. Use 'api-types' to list available names.")


def print_json(data: Any, compact: bool = False) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=None if compact else 2))


def command_overview(_args: argparse.Namespace) -> None:
    path = DATA_DIR / "prompts.yml"
    if not path.is_file():
        raise BridgeError(f"Bundled overview is missing: {path}")
    with path.open(encoding="utf-8") as handle:
        prompts = yaml.safe_load(handle) or {}
    docs = load_api_docs()
    text = prompts.get("initial_instructions") or ""
    print(text.replace("$api_types", ", ".join(sorted(docs))))


def command_api_types(_args: argparse.Namespace) -> None:
    for name in sorted(load_api_docs()):
        print(name)


def command_api_info(args: argparse.Namespace) -> None:
    docs = load_api_docs()
    type_name, data = find_api_type(docs, args.type)
    if not args.member:
        print(data.get("overview") or "")
        members = data.get("members") or {}
        for member_type, entries in members.items():
            print(f"\n## {member_type}")
            for member_name, description in entries.items():
                print(f"\n### {member_name}\n\n{description}")
        return

    for entries in (data.get("members") or {}).values():
        if args.member in entries:
            print(entries[args.member])
            return
    raise BridgeError(f"Member {args.member!r} not found in type {type_name!r}")


def command_status(args: argparse.Namespace) -> None:
    result = asyncio.run(request_control("status", args.control_port))
    result["plugin_manifest"] = f"http://{args.host}:{args.http_port}/manifest.json"
    print_json(result, args.json)


def command_execute(args: argparse.Namespace) -> None:
    if args.file:
        code = Path(args.file).read_text(encoding="utf-8")
    elif args.code is not None:
        code = args.code
    else:
        code = sys.stdin.read()
    result = asyncio.run(
        request_control("execute", args.control_port, code=code, timeout=args.timeout)
    )
    print_json(result, args.json)


def decode_byte_data(data: Any) -> bytes:
    """Decode the JSON representation of a plugin Uint8Array."""

    if isinstance(data, str):
        try:
            return base64.b64decode(data, validate=True)
        except ValueError:
            return data.encode("utf-8")
    if isinstance(data, list):
        return bytes(data)
    if isinstance(data, dict):
        try:
            keys = sorted(data, key=lambda key: int(key))
            return bytes(data[key] for key in keys)
        except (ValueError, TypeError) as exc:
            raise BridgeError("Unexpected object returned for exported bytes") from exc
    raise BridgeError(f"Unexpected export data type: {type(data).__name__}")


def absolute_output(path: str, force: bool) -> Path:
    output = Path(path)
    if not output.is_absolute():
        raise BridgeError("Output path must be absolute")
    if output.exists() and not force:
        raise BridgeError(f"Output already exists (use --force to overwrite): {output}")
    if not output.parent.is_dir():
        raise BridgeError(f"Output directory does not exist: {output.parent}")
    return output


def command_export(args: argparse.Namespace) -> None:
    output = absolute_output(args.output, args.force)
    shape_code = (
        "penpot.selection[0]"
        if args.shape_id == "selection"
        else f"penpotUtils.findShapeById({json.dumps(args.shape_id)})"
    )
    as_svg = "true" if args.format == "svg" else "false"
    code = f'return penpotUtils.exportImage({shape_code}, {json.dumps(args.mode)}, {as_svg});'
    execution = asyncio.run(
        request_control("execute", args.control_port, code=code, timeout=args.timeout)
    )
    raw = (execution or {}).get("result")
    output.write_bytes(decode_byte_data(raw))
    print_json(
        {
            "output": str(output),
            "bytes": output.stat().st_size,
            "format": args.format,
            "mode": args.mode,
            "shape_id": args.shape_id,
            "log": (execution or {}).get("log", ""),
        },
        args.json,
    )


def command_import(args: argparse.Namespace) -> None:
    source = Path(args.file)
    if not source.is_absolute():
        raise BridgeError("Image path must be absolute")
    if not source.is_file():
        raise BridgeError(f"Image not found: {source}")
    mime_type = MIME_TYPES.get(source.suffix.lower())
    if not mime_type:
        supported = ", ".join(sorted(MIME_TYPES))
        raise BridgeError(f"Unsupported image extension {source.suffix!r}; expected: {supported}")

    encoded = base64.b64encode(source.read_bytes()).decode("ascii")
    code = f"""
        const rectangle = await penpotUtils.importImage(
            {json.dumps(encoded)}, {json.dumps(mime_type)}, {json.dumps(source.name)},
            {json.dumps(args.x)}, {json.dumps(args.y)},
            {json.dumps(args.width)}, {json.dumps(args.height)});
        return {{ shapeId: rectangle.id }};
    """
    result = asyncio.run(
        request_control("execute", args.control_port, code=code, timeout=args.timeout)
    )
    print_json(result, args.json)


def command_serve(args: argparse.Namespace) -> None:
    manifest = PLUGIN_DIR / "manifest.json"
    if not manifest.is_file():
        raise BridgeError(f"Bundled Penpot plugin is missing: {manifest}")
    bridge = DirectBridge(PLUGIN_DIR)
    try:
        asyncio.run(bridge.run(args.host, args.websocket_port, args.http_port, args.control_port))
    except KeyboardInterrupt:
        print("Direct bridge stopped")


def command_files(args: argparse.Namespace) -> None:
    api = login()
    print_json(api.tree(), args.json)


def login() -> Any:
    """Penpot RPC client logged in with the skill `.env` (PENPOT_URL/EMAIL/PASSWORD)."""
    from penpot_session import PenpotApi
    from skill_env import ENV

    api = PenpotApi(ENV.url(), ENV.http_values())
    api.login(ENV.email(), ENV.password())
    return api


def command_connect(args: argparse.Namespace) -> None:
    from penpot_session import PenpotSession, log
    from skill_env import ENV

    signal.signal(signal.SIGTERM, raise_interrupt)
    api = login()
    if args.new:
        team_id, file_id = api.create_file(args.new, ENV.team())
    else:
        team_id, file_id = api.find_file(args.file, ENV.team())
    bridge = ensure_bridge(args.control_port, ENV.plugin_port())
    manifest = f"http://127.0.0.1:{ENV.plugin_port()}/manifest.json"
    request = screenshot_request_path(args.control_port)
    try:
        with PenpotSession(api, manifest, environ=ENV.browser_values()) as session:
            session.open_file(team_id, file_id)
            session.open_plugin()
            wait_plugin_connected(args.control_port)
            print_json({"connected": True, "team_id": team_id, "file_id": file_id,
                        "url": f"{ENV.url()}/#/workspace?team-id={team_id}&file-id={file_id}"}, args.json)
            sys.stdout.flush()
            log("Connected. Keep this process running; Ctrl+C to stop.")
            while True:
                if request.is_file():
                    target = request.read_text(encoding="utf-8").strip()
                    session.screenshot(target)
                    request.unlink()
                    request.with_suffix(".done").write_text(target, encoding="utf-8")
                time.sleep(0.5)
    except KeyboardInterrupt:
        log("Disconnected")
    finally:
        if bridge is not None:
            bridge.terminate()


def raise_interrupt(_signum: int, _frame: Any) -> None:
    """SIGTERM ends `connect` like Ctrl+C, so the browser and bridge child are closed."""
    raise KeyboardInterrupt


def ensure_bridge(control_port: int, http_port: int) -> subprocess.Popen[bytes] | None:
    """Start `serve` as a child process unless a bridge already listens."""
    try:
        asyncio.run(request_control("status", control_port))
        return None
    except BridgeError:
        pass
    child = subprocess.Popen(
        [sys.executable, str(Path(__file__).resolve()), "--control-port", str(control_port),
         "serve", "--http-port", str(http_port)],
        stdout=subprocess.DEVNULL,
    )
    for _ in range(40):
        time.sleep(0.25)
        try:
            asyncio.run(request_control("status", control_port))
            return child
        except BridgeError:
            continue
    child.terminate()
    raise BridgeError("Could not start the direct bridge")


def bridge_status(control_port: int) -> dict[str, Any]:
    """Bridge status from a worker thread (Playwright's sync API owns this thread's loop)."""
    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(asyncio.run, request_control("status", control_port)).result() or {}


def wait_plugin_connected(control_port: int, timeout: float = 30) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if bridge_status(control_port).get("plugin_connected"):
            return
        time.sleep(0.5)
    raise BridgeError("The plugin opened but did not connect to the bridge")


def screenshot_request_path(control_port: int) -> Path:
    return Path(tempfile.gettempdir()) / f"penpot-connect-{control_port}.req"


def command_screenshot(args: argparse.Namespace) -> None:
    output = absolute_output(args.output, args.force)
    request = screenshot_request_path(args.control_port)
    done = request.with_suffix(".done")
    done.unlink(missing_ok=True)
    request.write_text(str(output), encoding="utf-8")
    deadline = time.monotonic() + args.timeout
    while time.monotonic() < deadline:
        if done.is_file():
            done.unlink()
            print_json({"output": str(output), "bytes": output.stat().st_size}, args.json)
            return
        time.sleep(0.3)
    request.unlink(missing_ok=True)
    raise BridgeError("No `connect` session answered: start one with 'cli.py connect --file NAME'")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="penpot-direct",
        description="Operate an open Penpot design directly from Python — no MCP server.",
    )
    parser.add_argument("--json", action="store_true", help="Use compact JSON output")
    parser.add_argument(
        "--control-port", type=int, default=int(os.getenv("PENPOT_CONTROL_PORT", DEFAULT_CONTROL_PORT))
    )
    sub = parser.add_subparsers(dest="command", required=True)

    for name, handler, help_text in [
        ("overview", command_overview, "Print Penpot usage and Plugin API overview"),
        ("api-types", command_api_types, "List documented Plugin API types"),
    ]:
        sub.add_parser(name, help=help_text).set_defaults(handler=handler)

    api_info = sub.add_parser("api-info", help="Print documentation for a Plugin API type/member")
    api_info.add_argument("type")
    api_info.add_argument("member", nargs="?")
    api_info.set_defaults(handler=command_api_info)

    status = sub.add_parser("status", help="Check the direct bridge and plugin connection")
    status.add_argument("--host", default="127.0.0.1")
    status.add_argument("--http-port", type=int, default=4400)
    status.set_defaults(handler=command_status)

    execute = sub.add_parser("execute", help="Execute JavaScript in the open Penpot plugin")
    execute.add_argument("--code", help="JavaScript source; omit to read stdin")
    execute.add_argument("--file", help="Read JavaScript source from this file")
    execute.add_argument("--timeout", type=float, default=60)
    execute.set_defaults(handler=command_execute)

    export = sub.add_parser("export", help="Export a shape or image fill to PNG/SVG")
    export.add_argument("shape_id", help="Shape UUID or 'selection'")
    export.add_argument("--format", choices=("png", "svg"), default="png")
    export.add_argument("--mode", choices=("shape", "fill"), default="shape")
    export.add_argument("--output", required=True, help="Absolute destination path")
    export.add_argument("--force", action="store_true", help="Allow overwriting an existing file")
    export.add_argument("--timeout", type=float, default=120)
    export.set_defaults(handler=command_export)

    import_image = sub.add_parser("import", help="Import a local raster image into the open design")
    import_image.add_argument("file", help="Absolute JPEG/PNG/GIF/WebP path")
    import_image.add_argument("--x", type=float)
    import_image.add_argument("--y", type=float)
    import_image.add_argument("--width", type=float)
    import_image.add_argument("--height", type=float)
    import_image.add_argument("--timeout", type=float, default=120)
    import_image.set_defaults(handler=command_import)

    files = sub.add_parser("files", help="List Penpot teams, projects and files (uses the .env login)")
    files.set_defaults(handler=command_files)

    connect = sub.add_parser("connect", help="Open a file headless and connect the plugin (runs until Ctrl+C)")
    target = connect.add_mutually_exclusive_group(required=True)
    target.add_argument("--file", help="File id or exact name")
    target.add_argument("--new", metavar="NAME", help="Create a file with this name in Drafts, then open it")
    connect.set_defaults(handler=command_connect)

    screenshot = sub.add_parser("screenshot", help="PNG of the canvas from the running `connect` session")
    screenshot.add_argument("--output", required=True, help="Absolute destination path")
    screenshot.add_argument("--force", action="store_true", help="Allow overwriting an existing file")
    screenshot.add_argument("--timeout", type=float, default=30)
    screenshot.set_defaults(handler=command_screenshot)

    serve = sub.add_parser("serve", help="Run the Python plugin and control bridge")
    serve.add_argument("--host", default="127.0.0.1", help="Plugin/WebSocket listen address")
    serve.add_argument("--websocket-port", type=int, default=4402)
    serve.add_argument("--http-port", type=int, default=4400)
    serve.set_defaults(handler=command_serve)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.handler(args)
        return 0
    except (BridgeError, OSError, yaml.YAMLError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
