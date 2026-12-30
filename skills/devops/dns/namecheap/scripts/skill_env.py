"""Namecheap MCP skill settings and token file locations."""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from common.http.skill_env import HttpSkillEnv
from common.skill_env import WORKSPACE_ENV, SkillCred

DEFAULT_MCP_URL = "https://connector-mcp.namecheap.com/mcp"
DEFAULT_OAUTH_PORT = "8976"
ALLOWED_MCP_URLS = (DEFAULT_MCP_URL, "https://mcp.namecheap.com/mcp")


class NamecheapSkillEnv(HttpSkillEnv):
    def __init__(self) -> None:
        # SkillEnv fills the variable in, so remember whether the caller set it.
        self.workspace_set = bool(os.environ.get(WORKSPACE_ENV, "").strip())
        super().__init__("namecheap", Path(__file__))

    def apply_defaults(self, values: Mapping[str, str]) -> dict[str, str]:
        out = dict(values)
        out["NAMECHEAP_MCP_URL"] = out.get("NAMECHEAP_MCP_URL") or DEFAULT_MCP_URL
        out["NAMECHEAP_OAUTH_PORT"] = out.get("NAMECHEAP_OAUTH_PORT") or DEFAULT_OAUTH_PORT
        return out

    def verify(self, values: dict[str, str]) -> dict[str, str]:
        url = values["NAMECHEAP_MCP_URL"].rstrip("/")
        if url not in ALLOWED_MCP_URLS:
            raise SystemExit(f"NAMECHEAP_MCP_URL must be one of: {', '.join(ALLOWED_MCP_URLS)}")
        port = values["NAMECHEAP_OAUTH_PORT"]
        if not port.isdigit() or not 1024 <= int(port) <= 65535:
            raise SystemExit("NAMECHEAP_OAUTH_PORT must be a port between 1024 and 65535")
        return {
            **super().verify(values),
            "NAMECHEAP_MCP_URL": url,
            "NAMECHEAP_OAUTH_PORT": port,
        }

    def mcp_url(self) -> str:
        return self.env["NAMECHEAP_MCP_URL"]

    def oauth_port(self) -> int:
        return int(self.env["NAMECHEAP_OAUTH_PORT"])

    def _private_file(self, name: str) -> Path:
        if not self.workspace_set:
            raise SystemExit(f"Set {WORKSPACE_ENV} to the registered skill directory first.")
        return SkillCred("namecheap", [name]).file_path()

    def token_path(self) -> Path:
        return self._private_file("namecheap_token.json")

    def pending_path(self) -> Path:
        return self._private_file("namecheap_oauth_pending.json")


ENV = NamecheapSkillEnv()
