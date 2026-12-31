"""meta-google sign-in through AI-Login (relay / enterprise) or gws itself (local).

Run after the hub's Working directory block (env loaded). Mode = GOOGLE_AUTH_MODE in the hub .env:
- relay (default): sends the bot's own OAuth client (GOOGLE_WORKSPACE_CLI_CLIENT_ID / _SECRET, type
  Web application) and the scopes to GOOGLE_AI_LOGIN_URL; credentials come back with the client secret.
- enterprise: the server holds the company client and scopes; refresh goes through the server.
- local: `gws auth login` (localhost redirect: browser on this machine).

    python login.py --services gmail,drive      # relay / local (enterprise: no --services)
    python login.py --status | --logout

AI-Login modes print {"status": "waiting", "auth_url": …} then block until the user signs in.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

WS_PATH = "/api/v1/google/create_new_connection"
MODES = ("relay", "enterprise", "local")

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
    return skill_dir() / ".gws" / "ai-login.json"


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


def server_url() -> str:
    url = os.environ.get("GOOGLE_AI_LOGIN_URL", "").strip().rstrip("/")
    if not url.startswith(("https://", "http://")):
        raise SystemExit("GOOGLE_AI_LOGIN_URL is not set in the hub .env (e.g. https://login.example.com)")
    return url


def relay_client(services: str) -> dict:
    cid = os.environ.get("GOOGLE_WORKSPACE_CLI_CLIENT_ID", "").strip()
    secret = os.environ.get("GOOGLE_WORKSPACE_CLI_CLIENT_SECRET", "").strip()
    if not (cid and secret):
        raise SystemExit("relay mode: set GOOGLE_WORKSPACE_CLI_CLIENT_ID / _SECRET in the hub .env "
                         "(OAuth client of type Web application)")
    return {"client_id": cid, "client_secret": secret, "scopes": scopes_for(require_services(services))}


def login_ai_login(mode: str, services: str) -> int:
    from websockets.exceptions import ConnectionClosed
    from websockets.sync.client import connect

    base = server_url()
    ws_url = "ws" + base[len("http"):] + WS_PATH
    if mode == "enterprise" and services:
        print("meta-google: enterprise server — scopes are set by the company, --services ignored", file=sys.stderr)
    request = relay_client(services) if mode == "relay" else None
    try:
        with connect(ws_url, open_timeout=30, close_timeout=5, max_size=2**20) as ws:
            hello = json.loads(ws.recv(timeout=30))
            if hello.get("status") != "connected":
                emit(status="error", error=hello.get("error", f"unexpected message: {hello.get('status')}"))
                return 1
            if hello.get("mode") != mode:
                emit(status="error", error=f"server is in {hello.get('mode')} mode, GOOGLE_AUTH_MODE is {mode}: "
                                           f"set GOOGLE_AUTH_MODE={hello.get('mode')} in the hub .env")
                return 1
            if request:
                ws.send(json.dumps(request))
            while True:
                msg = json.loads(ws.recv())
                if msg.get("status") == "auth_url":
                    emit(status="waiting", mode=mode, auth_url=msg["auth_url"],
                         message="Send auth_url to the user; this command waits until they finish signing in.")
                elif msg.get("status") == "done":
                    return save(msg["credentials"], base, mode)
                else:
                    emit(status="error", error=msg.get("error", "unexpected message"))
                    return 1
    except ConnectionClosed as exc:
        emit(status="error", error=f"AI-Login closed the connection ({exc.rcvd.code if exc.rcvd else 'no code'}): "
                                   "start again for a new link")
    except OSError as exc:
        emit(status="error", error=f"AI-Login unreachable ({ws_url}): {exc}")
    return 1


def save(creds: dict, base: str, mode: str) -> int:
    if creds.get("type") == "ai_login":
        creds["server"] = base  # enterprise: skill_env.py refreshes through this server
    path = creds_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(creds, indent=2))
    path.chmod(0o600)
    emit(status="authenticated", mode=mode, scopes=creds.get("scopes", []),
         message="Re-run the Working directory block to load the new credentials.")
    return 0


def require_services(services: str) -> str:
    if not services:
        raise SystemExit("--services is required (e.g. gmail,drive or all)")
    return services


def login_local(scopes: list[str]) -> int:
    creds_path().unlink(missing_ok=True)  # otherwise it would shadow gws's own login
    return subprocess.call(["gws", "auth", "login", "--scopes", ",".join(scopes)], stdin=subprocess.DEVNULL)


def main() -> int:
    parser = argparse.ArgumentParser(description="meta-google sign-in (relay, enterprise or local)")
    parser.add_argument("--services", default="", help="comma-separated: gmail,drive,… or all")
    parser.add_argument("--status", action="store_true", help="show which credentials gws will use")
    parser.add_argument("--logout", action="store_true", help="delete stored credentials")
    args = parser.parse_args()
    mode = os.environ.get("GOOGLE_AUTH_MODE", "relay").strip() or "relay"
    if mode not in MODES:
        raise SystemExit(f"GOOGLE_AUTH_MODE must be one of {', '.join(MODES)}, not {mode!r}")
    if args.logout:
        creds_path().unlink(missing_ok=True)
        subprocess.call(["gws", "auth", "logout"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        emit(status="logged_out")
        return 0
    if args.status:
        path = creds_path()
        stored = json.loads(path.read_text()) if path.exists() else None
        emit(mode=mode, ai_login=bool(stored), type=stored and stored.get("type"), scopes=stored and stored.get("scopes"))
        return subprocess.call(["gws", "auth", "status"]) if not stored else 0
    if mode == "local":
        return login_local(scopes_for(require_services(args.services)))
    return login_ai_login(mode, args.services)


if __name__ == "__main__":
    raise SystemExit(main())
