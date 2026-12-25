"""meta-google sign-in. Run after the hub's Working directory block (env loaded).

GOOGLE_AUTH_MODE=meta-connection (default): POST to the meta-connection server, print the Google
URL for the user, wait on the WebSocket, store the credentials in $CURRENT_SKILL_DIRECTORY/.gws/.
GOOGLE_AUTH_MODE=local: `gws auth login` (localhost redirect — browser on the same machine).

    python login.py --services gmail,drive      # sign in (enterprise server: no --services, it sets them)
    python login.py --status | --logout
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

P = "https://www.googleapis.com/auth/"
SERVICE_SCOPES: dict[str, list[str]] = {
    "gmail": ["gmail.modify", "gmail.settings.basic"],
    "calendar": ["calendar"],
    "drive": ["drive"],
    "sheets": ["spreadsheets"],
    "docs": ["documents"],
    "slides": ["presentations"],
    "tasks": ["tasks"],
    "people": ["contacts", "directory.readonly"],
    "chat": ["chat.spaces", "chat.messages", "chat.memberships"],
    "forms": ["forms.body", "forms.responses.readonly"],
    "keep": ["keep"],
    "meet": ["meetings.space.created", "meetings.space.readonly"],
    "classroom": ["classroom.courses", "classroom.rosters", "classroom.coursework.students",
                  "classroom.announcements", "classroom.topics"],
    "script": ["script.projects", "script.deployments"],
    "events": ["chat.messages.readonly", "pubsub"],
    "admin-reports": ["admin.reports.audit.readonly", "admin.reports.usage.readonly"],
    "modelarmor": ["cloud-platform"],
    "workflow": ["calendar", "tasks", "gmail.modify", "drive", "chat.messages"],
}
ALIASES = {"contacts": "people", "email": "gmail", "reports": "admin-reports", "wf": "workflow",
           "apps-script": "script"}


def skill_dir() -> Path:
    path = os.environ.get("CURRENT_SKILL_DIRECTORY")
    if not path:
        raise SystemExit("CURRENT_SKILL_DIRECTORY is not set: run the meta-google Working directory block first")
    return Path(path)


def creds_path() -> Path:
    return skill_dir() / ".gws" / "meta-connection.json"


def emit(**payload: object) -> None:
    print(json.dumps(payload), flush=True)


def scopes_for(services: str) -> list[str]:
    scopes: set[str] = set()
    for raw in services.split(","):
        name = ALIASES.get(raw.strip(), raw.strip())
        if name == "all":
            scopes.update(P + s for group in SERVICE_SCOPES.values() for s in group)
        elif name in SERVICE_SCOPES:
            scopes.update(P + s for s in SERVICE_SCOPES[name])
        elif name:
            raise SystemExit(f"unknown service {name!r}; known: {', '.join(SERVICE_SCOPES)}, all")
    return sorted(scopes)


def http_json(url: str, payload: dict | None = None, key: str = "") -> dict:
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode(errors="replace")
        raise SystemExit(f"meta-connection {exc.code}: {detail}") from None
    except urllib.error.URLError as exc:
        raise SystemExit(f"meta-connection unreachable ({url}): {exc.reason}") from None


def relay_client_secret() -> dict:
    """Bot's own OAuth client for relay servers: .env keys first, else .gws/client_secret.json."""
    cid = os.environ.get("GOOGLE_WORKSPACE_CLI_CLIENT_ID", "").strip()
    secret = os.environ.get("GOOGLE_WORKSPACE_CLI_CLIENT_SECRET", "").strip()
    if cid and secret:
        return {"web": {"client_id": cid, "client_secret": secret}}
    file = skill_dir() / ".gws" / "client_secret.json"
    if file.exists():
        return json.loads(file.read_text())
    raise SystemExit("relay server: set GOOGLE_WORKSPACE_CLI_CLIENT_ID / _SECRET in the hub .env "
                     "(OAuth client of type Web application)")


def login_meta_connection(services: str) -> int:
    from websockets.sync.client import connect

    base = os.environ.get("GOOGLE_META_CONNECTION_URL", "").rstrip("/")
    if not base:
        raise SystemExit("GOOGLE_META_CONNECTION_URL is not set in the hub .env")
    key = os.environ.get("GOOGLE_META_CONNECTION_KEY", "").strip()
    google = http_json(f"{base}/health").get("providers", {}).get("google")
    if not google:
        raise SystemExit(f"{base} does not serve the google provider")
    body: dict = {}
    if google["mode"] == "relay":
        body = {"scopes": scopes_for(require_services(services)), "client_secret": relay_client_secret()}
    elif services:
        print("meta-google: enterprise server — scopes are set by the company, --services ignored", file=sys.stderr)
    session = http_json(f"{base}/google/sessions", body, key)
    emit(status="waiting", mode=session["mode"], auth_url=session["auth_url"], expires_in=session["expires_in"],
         message="Send auth_url to the user; this command waits until they finish signing in.")
    with connect(f"{session['ws_url']}?token={session['ws_token']}", open_timeout=30) as ws:
        result = json.loads(ws.recv(timeout=session["expires_in"] + 30))
    if result.get("status") != "done":
        emit(status=result.get("status", "error"), error=result.get("error"))
        return 1
    creds = result["credentials"]
    if creds.get("type") == "ai_login":
        creds["api_key_env"] = "GOOGLE_META_CONNECTION_KEY"
    path = creds_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(creds, indent=2))
    path.chmod(0o600)
    emit(status="authenticated", mode=result["mode"], scopes=creds.get("scopes", []),
         message="Re-run the Working directory block to load the new credentials.")
    return 0


def require_services(services: str) -> str:
    if not services:
        raise SystemExit("--services is required (e.g. gmail,drive or all)")
    return services


def login_local(scopes: list[str]) -> int:
    creds_path().unlink(missing_ok=True)  # otherwise it would shadow gws's own login
    # explicit --scopes: no interactive picker, same scopes as meta-connection
    return subprocess.call(["gws", "auth", "login", "--scopes", ",".join(scopes)], stdin=subprocess.DEVNULL)


def main() -> int:
    parser = argparse.ArgumentParser(description="meta-google sign-in (meta-connection or local)")
    parser.add_argument("--services", default="", help="comma-separated: gmail,drive,… or all")
    parser.add_argument("--status", action="store_true", help="show which credentials gws will use")
    parser.add_argument("--logout", action="store_true", help="delete stored credentials")
    args = parser.parse_args()
    mode = os.environ.get("GOOGLE_AUTH_MODE", "meta-connection").strip() or "meta-connection"
    if args.logout:
        creds_path().unlink(missing_ok=True)
        subprocess.call(["gws", "auth", "logout"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        emit(status="logged_out")
        return 0
    if args.status:
        path = creds_path()
        stored = json.loads(path.read_text()) if path.exists() else None
        emit(mode=mode, meta_connection=bool(stored), type=stored and stored.get("type"),
             scopes=stored and stored.get("scopes"))
        return subprocess.call(["gws", "auth", "status"]) if not stored else 0
    if mode == "local":
        return login_local(scopes_for(require_services(args.services)))
    if mode != "meta-connection":
        raise SystemExit(f"GOOGLE_AUTH_MODE must be meta-connection or local, not {mode!r}")
    return login_meta_connection(args.services)


if __name__ == "__main__":
    raise SystemExit(main())
