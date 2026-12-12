"""Direct WebSocket bridge between the Penpot plugin and the Python CLI.

No Model Context Protocol server or client is involved. The browser plugin owns
access to the Penpot canvas; this module only transports explicit plugin tasks.
"""

from __future__ import annotations

import asyncio
import json
import uuid
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from typing import Any


class BridgeError(RuntimeError):
    """A direct bridge operation failed."""


class PluginHTTPServer(ThreadingHTTPServer):
    """Static plugin server with CORS enabled for Penpot's plugin loader."""

    def __init__(self, address: tuple[str, int], directory: Path):
        handler = partial(CorsPluginRequestHandler, directory=str(directory))
        super().__init__(address, handler)


class CorsPluginRequestHandler(SimpleHTTPRequestHandler):
    """Serve the bundled plugin without access logs or cross-origin failures."""

    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, _format: str, *args: Any) -> None:
        return


class DirectBridge:
    """Own one plugin connection and correlate task requests with responses."""

    def __init__(self, plugin_directory: Path):
        self.plugin_directory = plugin_directory
        self.plugin_socket: Any = None
        self.pending: dict[str, asyncio.Future[Any]] = {}
        self.http_server: PluginHTTPServer | None = None
        self.http_thread: Thread | None = None

    @property
    def connected(self) -> bool:
        return self.plugin_socket is not None

    async def plugin_handler(self, websocket: Any) -> None:
        if self.connected:
            await websocket.close(code=1013, reason="Another Penpot plugin is already connected")
            return

        self.plugin_socket = websocket
        try:
            async for raw_message in websocket:
                try:
                    response = json.loads(raw_message)
                    task_id = response["id"]
                    future = self.pending.pop(task_id, None)
                    if future is None or future.done():
                        continue
                    if response.get("success"):
                        future.set_result(response.get("data"))
                    else:
                        future.set_exception(
                            BridgeError(response.get("error") or "The Penpot plugin task failed")
                        )
                except (json.JSONDecodeError, KeyError, TypeError) as exc:
                    raise BridgeError(f"Invalid response from Penpot plugin: {raw_message!r}") from exc
        finally:
            if self.plugin_socket is websocket:
                self.plugin_socket = None
            for future in self.pending.values():
                if not future.done():
                    future.set_exception(BridgeError("The Penpot plugin disconnected"))
            self.pending.clear()

    async def execute(self, code: str, timeout: float = 30) -> Any:
        if not code.strip():
            raise BridgeError("JavaScript code cannot be empty")
        if not self.connected:
            raise BridgeError(
                "No Penpot Direct Bridge plugin is connected. Open the design in Penpot, "
                "load the bundled plugin, then click Connect."
            )

        task_id = str(uuid.uuid4())
        loop = asyncio.get_running_loop()
        future: asyncio.Future[Any] = loop.create_future()
        self.pending[task_id] = future
        request = {"id": task_id, "task": "executeCode", "params": {"code": code}}
        try:
            await self.plugin_socket.send(json.dumps(request))
            return await asyncio.wait_for(future, timeout=timeout)
        except TimeoutError as exc:
            self.pending.pop(task_id, None)
            raise BridgeError(f"Penpot plugin task timed out after {timeout:g} seconds") from exc
        except Exception:
            self.pending.pop(task_id, None)
            raise

    async def control_handler(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        try:
            line = await reader.readline()
            if not line:
                return
            request = json.loads(line)
            action = request.get("action")
            if action == "status":
                result = {
                    "plugin_connected": self.connected,
                    "transport": "direct-websocket-python",
                    "mcp_required": False,
                }
            elif action == "execute":
                result = await self.execute(
                    str(request.get("code") or ""), timeout=float(request.get("timeout") or 30)
                )
            else:
                raise BridgeError(f"Unknown control action: {action!r}")
            response = {"ok": True, "data": result}
        except Exception as exc:
            response = {"ok": False, "error": str(exc)}

        writer.write(json.dumps(response).encode("utf-8") + b"\n")
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    def start_plugin_http(self, host: str, port: int) -> None:
        self.http_server = PluginHTTPServer((host, port), self.plugin_directory)
        self.http_thread = Thread(target=self.http_server.serve_forever, daemon=True)
        self.http_thread.start()

    async def run(self, host: str, websocket_port: int, http_port: int, control_port: int) -> None:
        try:
            import websockets
        except ImportError as exc:
            raise BridgeError(
                "The 'websockets' package is missing. Run the Meta-Skills dependency installer first."
            ) from exc

        self.start_plugin_http(host, http_port)
        async with websockets.serve(
            self.plugin_handler,
            host,
            websocket_port,
            max_size=64 * 1024 * 1024,
            ping_interval=20,
            ping_timeout=20,
        ):
            async with await asyncio.start_server(
                self.control_handler,
                "127.0.0.1",
                control_port,
                limit=64 * 1024 * 1024,
            ):
                print(f"Plugin manifest: http://{host}:{http_port}/manifest.json", flush=True)
                print(f"Direct WebSocket: ws://{host}:{websocket_port}", flush=True)
                print(f"CLI control: 127.0.0.1:{control_port} (localhost only)", flush=True)
                await asyncio.Future()


async def request_control(action: str, control_port: int, **payload: Any) -> Any:
    """Send one command to the local Python bridge and return its result."""

    request = {"action": action, **payload}
    try:
        reader, writer = await asyncio.open_connection("127.0.0.1", control_port, limit=64 * 1024 * 1024)
    except OSError as exc:
        raise BridgeError(
            f"The direct bridge is not running on 127.0.0.1:{control_port}. "
            "Start it with 'python scripts/cli.py serve'."
        ) from exc

    try:
        writer.write(json.dumps(request).encode("utf-8") + b"\n")
        await writer.drain()
        line = await reader.readline()
        if not line:
            raise BridgeError("The direct bridge returned no response")
        response = json.loads(line)
    finally:
        writer.close()
        await writer.wait_closed()

    if not response.get("ok"):
        raise BridgeError(response.get("error") or "Direct bridge command failed")
    return response.get("data")
