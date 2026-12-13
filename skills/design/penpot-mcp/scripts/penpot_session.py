"""Penpot login, file lookup and headless plugin connection for the `connect` command.

`PenpotApi` talks to the Penpot RPC backend (login, teams, projects, files).
`PenpotSession` opens a file in headless Chromium, opens the Penpot Direct Bridge
plugin from the profile's plugin manager (installing it when missing) and clicks
Connect, so the Python bridge gets a plugin without any manual step.
"""

from __future__ import annotations

import sys
import time
from typing import Any

from common.browser import Browser
from common.http import HttpClient

PLUGIN_NAME = "Penpot Direct Bridge"
# Chrome blocks a plain-HTTP remote page from fetching 127.0.0.1 (Private Network Access).
PNA_FLAGS = (
    "--disable-features=BlockInsecurePrivateNetworkRequests,PrivateNetworkAccessSendPreflights,"
    "PrivateNetworkAccessRespectPreflightResults,LocalNetworkAccessChecks"
)


def log(message: str) -> None:
    print(message, file=sys.stderr, flush=True)


class PenpotApi:
    """Minimal Penpot RPC client (`/api/rpc/command/<name>`)."""

    def __init__(self, url: str, environ: dict[str, str]) -> None:
        self.url = url
        self.http = HttpClient(f"{url}/api/rpc/command", environ=environ, headers={"Accept": "application/json"})

    def rpc(self, command: str, **params: Any) -> Any:
        return self.http.request("POST", command, json=params, expect_json=True)

    def login(self, email: str, password: str) -> dict[str, Any]:
        return self.rpc("login-with-password", email=email, password=password)

    def cookies(self) -> list[dict[str, Any]]:
        """Session cookies in Playwright `add_cookies` format."""
        return [{"name": c.name, "value": c.value, "url": self.url} for c in self.http.session.cookies]

    def tree(self) -> list[dict[str, Any]]:
        """Teams → projects → files (ids and names)."""
        teams = []
        for team in self.rpc("get-teams"):
            projects = []
            for project in self.rpc("get-projects", teamId=team["id"]):
                files = self.rpc("get-project-files", projectId=project["id"])
                projects.append({
                    "id": project["id"],
                    "name": project["name"],
                    "is_default": bool(project.get("isDefault")),
                    "files": [{"id": f["id"], "name": f["name"]} for f in files],
                })
            teams.append({"id": team["id"], "name": team["name"], "projects": projects})
        return teams

    def find_file(self, file: str, team: str = "") -> tuple[str, str]:
        """(team_id, file_id) for a file id or exact name, optionally limited to one team."""
        matches = [
            (t["id"], f["id"])
            for t in self.tree() if not team or team in (t["id"], t["name"])
            for p in t["projects"] for f in p["files"]
            if file in (f["id"], f["name"])
        ]
        if not matches:
            raise SystemExit(f"Penpot file not found: {file!r} (list them with the `files` command)")
        if len(matches) > 1:
            raise SystemExit(f"Several files match {file!r}: pass its id or PENPOT_TEAM")
        return matches[0]

    def create_file(self, name: str, team: str = "") -> tuple[str, str]:
        """Create a file in the Drafts project of the first (or named) team."""
        for t in self.tree():
            if team and team not in (t["id"], t["name"]):
                continue
            drafts = next((p for p in t["projects"] if p["is_default"]), t["projects"][0])
            created = self.rpc("create-file", name=name, projectId=drafts["id"])
            return t["id"], created["id"]
        raise SystemExit(f"Penpot team not found: {team!r}")


class PenpotSession(Browser):
    """Headless Chromium holding one open Penpot file with the bridge plugin connected."""

    def __init__(self, api: PenpotApi, manifest_url: str, *, environ: dict[str, str]) -> None:
        super().__init__(environ=environ)
        self.api = api
        self.manifest_url = manifest_url
        self.page: Any = None

    def start(self) -> Any:
        from playwright.sync_api import Error, sync_playwright

        self._playwright = sync_playwright().start()
        options = self.chromium_launch_options()
        options["args"] = [*options.get("args", []), PNA_FLAGS]
        try:
            return self._playwright.chromium.launch(**options)
        except Error:
            log("Bundled Chromium unavailable, using the installed Chrome")
            return self._playwright.chromium.launch(channel="chrome", **options)

    def shutdown(self) -> None:
        playwright = getattr(self, "_playwright", None)
        self._playwright = None
        if playwright is not None:
            playwright.stop()

    def open_file(self, team_id: str, file_id: str) -> None:
        context = self.browser.new_context(viewport={"width": 1600, "height": 1000})
        context.add_cookies(self.api.cookies())
        self.page = context.new_page()
        self.page.goto(f"{self.api.url}/#/workspace?team-id={team_id}&file-id={file_id}")
        self.page.wait_for_function("typeof globalThis['\\u0275loadPlugin'] === 'function'", timeout=90_000)
        time.sleep(5)  # workspace finishes loading fonts and the canvas after the plugin runtime

    def open_plugin(self) -> None:
        """Open the bridge plugin from the plugin manager, installing it first if needed."""
        page = self.page
        self.open_manager()
        if page.get_by_text(PLUGIN_NAME, exact=True).count() == 0:
            log(f"Installing the plugin from {self.manifest_url}")
            page.get_by_placeholder("Write a plugin URL").fill(self.manifest_url)
            page.get_by_role("button", name="Install").click()
            allow = page.get_by_role("button", name="Allow")
            allow.wait_for(timeout=15_000)
            allow.click()
            time.sleep(3)
            if self.connect_button() is not None:  # Penpot may open the plugin right after install
                self.click_connect()
                return
            if page.get_by_placeholder("Write a plugin URL").count() == 0:
                self.open_manager()
            page.get_by_text(PLUGIN_NAME, exact=True).first.wait_for(timeout=15_000)
        row = page.get_by_text(PLUGIN_NAME, exact=True).first
        row.locator("xpath=ancestor::*[.//button][1]").get_by_role("button", name="Open").click()
        self.click_connect()

    def open_manager(self) -> None:
        """Plugin manager (Ctrl+Alt+P); the shortcut is ignored until the canvas has focus."""
        field = self.page.get_by_placeholder("Write a plugin URL")
        for _ in range(4):
            self.page.mouse.click(800, 500)
            self.page.keyboard.press("Control+Alt+P")
            try:
                field.wait_for(timeout=5_000)
                time.sleep(1)  # installed plugins list renders after the URL field
                return
            except Exception:
                self.page.keyboard.press("Escape")
        raise SystemExit("Could not open the Penpot plugin manager (Ctrl+Alt+P)")

    def connect_button(self) -> Any:
        for frame in self.page.frames:
            button = frame.query_selector("button[data-handler='connect-mcp']")
            if button:
                return button
        return None

    def click_connect(self) -> None:
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            button = self.connect_button()
            if button is not None:
                button.click()
                return
            time.sleep(0.5)
        raise SystemExit("Plugin panel did not open: check the plugin manifest URL and the bridge (`serve`)")

    def screenshot(self, path: str) -> None:
        """Fit the whole page in view and save a PNG of the canvas."""
        self.page.keyboard.press("Escape")
        self.page.keyboard.press("Shift+1")
        time.sleep(2)
        self.page.screenshot(path=path)
