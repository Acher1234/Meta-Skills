"""meta-google environment: exports gws variables for the registered skill directory.

Credentials from scripts/login.py (`.gws/meta-connection.json`):
- relay server → `authorized_user` file, handed to gws via GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE;
- enterprise server → no client secret here: the access token is refreshed through the server's
  /google/refresh endpoint and exported as GOOGLE_WORKSPACE_CLI_TOKEN (valid ~1 h, re-run to renew).
Local mode (`gws auth login`) needs nothing extra: gws reads its own files in `.gws/`.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from common.skill_env import SkillEnv, env_load_main

OPTIONAL_KEYS = (
    "GOOGLE_AUTH_MODE",
    "GOOGLE_META_CONNECTION_URL",
    "GOOGLE_META_CONNECTION_KEY",
    "GOOGLE_WORKSPACE_CLI_CLIENT_ID",
    "GOOGLE_WORKSPACE_CLI_CLIENT_SECRET",
    "GOOGLE_WORKSPACE_PROJECT_ID",
)


def _warn(message: str) -> None:
    print(f"meta-google: {message}", file=sys.stderr)


_TOKEN_CACHE: dict[str, str | None] = {}  # SkillEnv calls verify() more than once per run


def _enterprise_token(path: Path, creds: dict, key: str) -> str | None:
    """Return a valid access token, refreshing it through the meta-connection server if needed."""
    if str(path) in _TOKEN_CACHE:
        return _TOKEN_CACHE[str(path)]
    _TOKEN_CACHE[str(path)] = _refresh_if_needed(path, creds, key)
    return _TOKEN_CACHE[str(path)]


def _refresh_if_needed(path: Path, creds: dict, key: str) -> str | None:
    expiry = datetime.fromisoformat(creds.get("expiry", "1970-01-01T00:00:00+00:00"))
    if creds.get("token") and expiry - datetime.now(timezone.utc) > timedelta(minutes=5):
        return creds["token"]
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    req = urllib.request.Request(f"{creds['server']}/{creds.get('provider', 'google')}/refresh", method="POST", headers=headers,
                                 data=json.dumps({"refresh_token": creds["refresh_token"]}).encode())
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            fresh = json.loads(resp.read())
    except (urllib.error.URLError, TimeoutError) as exc:
        _warn(f"token refresh via {creds['server']} failed ({exc}); run scripts/login.py again")
        return None
    creds.update(token=fresh["access_token"], expiry=fresh["expiry"])
    path.write_text(json.dumps(creds, indent=2))
    return creds["token"]


class GoogleSkillEnv(SkillEnv):
    def __init__(self) -> None:
        super().__init__("meta-google", Path(__file__))

    def verify(self, values: dict[str, str]) -> dict[str, str]:
        verified = {k: values[k].strip() for k in OPTIONAL_KEYS if values.get(k, "").strip()}
        verified.setdefault("GOOGLE_AUTH_MODE", "meta-connection")
        gws_dir = self.env_path().parent / ".gws"
        # gws keeps its credentials next to the registered SKILL.md, never in ~/.config/gws.
        verified["GOOGLE_WORKSPACE_CLI_CONFIG_DIR"] = str(gws_dir)
        verified["GOOGLE_WORKSPACE_CLI_KEYRING_BACKEND"] = "file"
        stored = gws_dir / "meta-connection.json"
        if stored.exists():
            creds = json.loads(stored.read_text())
            if creds.get("type") == "authorized_user":
                verified["GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE"] = str(stored)
            elif creds.get("type") == "ai_login":
                token = _enterprise_token(stored, creds, verified.get("GOOGLE_META_CONNECTION_KEY", ""))
                if token:
                    verified["GOOGLE_WORKSPACE_CLI_TOKEN"] = token
        return verified


ENV = GoogleSkillEnv()

if __name__ == "__main__":
    raise SystemExit(env_load_main(ENV, sys.argv[1:]))
