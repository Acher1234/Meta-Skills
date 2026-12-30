"""Minimal MCP client (Streamable HTTP) for the Namecheap server."""

from __future__ import annotations

import json
from typing import Any

from common.http import HttpError

from oauth import AuthError, access_token, http_client
from skill_env import ENV

PROTOCOL_VERSION = "2025-06-18"
TOOL_TIMEOUT = 120.0


class McpError(RuntimeError):
    """Error answered by the server, kept as data for the JSON output."""

    def __init__(self, error: Any):
        self.error = error
        super().__init__(str(error))


class NamecheapMcp:
    def __init__(self) -> None:
        self.http = http_client()
        self.url = ENV.mcp_url()
        self.token = access_token()
        self.session_id: str | None = None
        self.version = PROTOCOL_VERSION
        self._id = 0
        result = self._rpc(
            "initialize",
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "meta-skills-namecheap", "version": "1.0"},
            },
        )
        self.version = result.get("protocolVersion", PROTOCOL_VERSION)
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def _post(self, message: dict[str, Any]) -> Any:
        for attempt in range(2):
            headers = {
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/json, text/event-stream",
                "MCP-Protocol-Version": self.version,
            }
            if self.session_id:
                headers["Mcp-Session-Id"] = self.session_id
            try:
                response = self.http.send(
                    "POST", self.url, json=message, headers=headers, timeout=TOOL_TIMEOUT
                )
            except HttpError as exc:
                # A 401 was refused before running, so repeating it is safe.
                if exc.status == 401 and attempt == 0:
                    self.token = access_token(rejected=self.token)
                    continue
                if exc.status == 401:
                    raise AuthError("Namecheap refused the session; run: auth login") from exc
                raise
            self.session_id = response.headers.get("Mcp-Session-Id", self.session_id)
            return response
        raise AssertionError("unreachable")

    def _rpc(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        self._id += 1
        response = self._post(
            {"jsonrpc": "2.0", "id": self._id, "method": method, "params": params}
        )
        for message in _messages(response):
            if message.get("id") == self._id and ("result" in message or "error" in message):
                if "error" in message:
                    raise McpError(message["error"])
                return message["result"]
        raise McpError({"message": f"no answer to {method}"})

    def list_tools(self) -> list[dict[str, Any]]:
        tools: list[dict[str, Any]] = []
        params: dict[str, Any] = {}
        while True:
            page = self._rpc("tools/list", params)
            tools += page.get("tools", [])
            if not page.get("nextCursor"):
                return tools
            params = {"cursor": page["nextCursor"]}

    def call(self, tool: str, arguments: dict[str, Any]) -> Any:
        """Call a tool by name; tools hidden by catalog mode answer too."""
        result = self._rpc("tools/call", {"name": tool, "arguments": arguments})
        data = _result_data(result)
        if result.get("isError"):
            raise McpError(data.get("error", data) if isinstance(data, dict) else {"detail": data})
        return data


def _messages(response: Any) -> list[dict[str, Any]]:
    """JSON-RPC messages from a JSON or SSE body."""
    response.encoding = "utf-8"
    if "text/event-stream" not in response.headers.get("Content-Type", "").lower():
        body = response.json()
        return body if isinstance(body, list) else [body]
    messages = []
    for event in response.text.replace("\r\n", "\n").split("\n\n"):
        data = "\n".join(
            line[5:].removeprefix(" ") for line in event.split("\n") if line.startswith("data:")
        )
        if data:
            messages.append(json.loads(data))
    return messages


def _result_data(result: dict[str, Any]) -> Any:
    if result.get("structuredContent") is not None:
        return result["structuredContent"]
    text = "\n".join(
        item.get("text", "") for item in result.get("content", []) if item.get("type") == "text"
    )
    try:
        return json.loads(text)
    except ValueError:
        return text
