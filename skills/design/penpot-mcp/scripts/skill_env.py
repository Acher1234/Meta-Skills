"""Penpot skill settings (login used by the `connect` and `files` commands)."""

from __future__ import annotations

import sys
from collections.abc import Mapping
from pathlib import Path

from common.browser.skill_env import BrowserSkillEnv
from common.http.skill_env import HttpSkillEnv
from common.skill_env import env_load_main


class PenpotSkillEnv(HttpSkillEnv, BrowserSkillEnv):
    DEFAULT_PLUGIN_PORT = "4400"
    required_keys = ("PENPOT_URL", "PENPOT_EMAIL", "PENPOT_PASSWORD")

    def __init__(self) -> None:
        super().__init__("penpot-mcp", Path(__file__))

    def apply_defaults(self, values: Mapping[str, str]) -> dict[str, str]:
        out = dict(values)
        if not out.get("PENPOT_PLUGIN_PORT", "").strip():
            out["PENPOT_PLUGIN_PORT"] = self.DEFAULT_PLUGIN_PORT
        return out

    def verify(self, values: dict[str, str]) -> dict[str, str]:
        verified = super().verify(values)
        verified.update(self.verify_required_keys(values))
        verified["PENPOT_URL"] = verified["PENPOT_URL"].rstrip("/")
        port = values["PENPOT_PLUGIN_PORT"].strip()
        if not port.isdigit():
            raise SystemExit(f"PENPOT_PLUGIN_PORT must be a port number — edit {self.env_path()}")
        verified["PENPOT_PLUGIN_PORT"] = port
        team = values.get("PENPOT_TEAM", "").strip()
        if team:
            verified["PENPOT_TEAM"] = team
        return verified

    def url(self) -> str:
        return self.env["PENPOT_URL"]

    def email(self) -> str:
        return self.env["PENPOT_EMAIL"]

    def password(self) -> str:
        return self.env["PENPOT_PASSWORD"]

    def plugin_port(self) -> int:
        return int(self.env["PENPOT_PLUGIN_PORT"])

    def team(self) -> str:
        return self.env.get("PENPOT_TEAM", "")


ENV = PenpotSkillEnv()

if __name__ == "__main__":
    raise SystemExit(env_load_main(ENV, sys.argv[1:]))
