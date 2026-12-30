"""OAuth 2.1 sign-in for the Namecheap MCP (dynamic registration, PKCE, refresh)."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import secrets
import sys
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlencode, urlsplit

from common.http import HttpClient, HttpError

from skill_env import ENV

CLIENT_NAME = "Meta-Skills CLI"
USER_AGENT = "meta-skills-namecheap/1.0"
EXPIRY_MARGIN = 60


class AuthError(RuntimeError):
    """Sign-in is missing, refused or expired."""


def http_client() -> HttpClient:
    return HttpClient(environ=ENV.http_values(), user_agent=USER_AGENT)


def _read(path: Path) -> dict[str, Any] | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except ValueError as exc:
        raise AuthError(f"{path} is not valid JSON; delete it and run: auth login") from exc


def _write_private(path: Path, data: dict[str, Any]) -> None:
    """Atomic write, readable by the owner only."""
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
    os.replace(tmp, path)


def _https(url: str) -> str:
    """Only send codes and tokens to Namecheap over HTTPS."""
    parts = urlsplit(url)
    host = parts.hostname or ""
    if parts.scheme != "https" or not (host == "namecheap.com" or host.endswith(".namecheap.com")):
        raise AuthError(f"unexpected OAuth endpoint: {url}")
    return url


def start(*, read_only: bool = False) -> str:
    """Register a client, save the pending sign-in and return the URL to open."""
    http = http_client()
    mcp_url = ENV.mcp_url()
    origin = mcp_url.removesuffix("/mcp")
    resource = http.get(f"{origin}/.well-known/oauth-protected-resource", expect_json=True)
    server = http.get(f"{origin}/.well-known/oauth-authorization-server", expect_json=True)
    base = urlsplit(origin).hostname or ""
    # The base scope alone grants every tool, so read-only must leave it out.
    scopes = ["openid", "offline_access", f"{base}.read"]
    if not read_only:
        scopes += [base, f"{base}.write"]
    redirect_uri = f"http://127.0.0.1:{ENV.oauth_port()}/callback"
    client = http.post(
        _https(server["registration_endpoint"]),
        json={
            "client_name": CLIENT_NAME,
            "redirect_uris": [redirect_uri],
            "grant_types": ["authorization_code", "refresh_token"],
            "response_types": ["code"],
            "token_endpoint_auth_method": "none",
            "scope": " ".join(scopes),
        },
        expect_json=True,
    )
    verifier = secrets.token_urlsafe(64)
    digest = hashlib.sha256(verifier.encode()).digest()
    pending = {
        "mcp_url": mcp_url,
        "client_id": client["client_id"],
        "redirect_uri": redirect_uri,
        "resource": resource["resource"],
        "token_endpoint": _https(server["token_endpoint"]),
        "state": secrets.token_urlsafe(32),
        "verifier": verifier,
    }
    _write_private(ENV.pending_path(), pending)
    query = {
        "client_id": pending["client_id"],
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": " ".join(scopes),
        "state": pending["state"],
        "code_challenge": base64.urlsafe_b64encode(digest).rstrip(b"=").decode(),
        "code_challenge_method": "S256",
        "resource": pending["resource"],
    }
    return f"{_https(server['authorization_endpoint'])}?{urlencode(query)}"


def finish(callback_url: str) -> dict[str, Any]:
    """Exchange the code in the redirect URL for tokens."""
    pending = _read(ENV.pending_path())
    if pending is None:
        raise AuthError("no sign-in in progress; run: auth start")
    params = {key: values[0] for key, values in parse_qs(urlsplit(callback_url).query).items()}
    if not secrets.compare_digest(params.get("state", "").encode(), pending["state"].encode()):
        raise AuthError("OAuth state mismatch; run the sign-in again")
    if "error" in params:
        raise AuthError(f"{params['error']}: {params.get('error_description', '')}".rstrip(": "))
    if "code" not in params:
        raise AuthError("the redirect URL has no code")
    tokens = _token_request(
        pending["token_endpoint"],
        {
            "grant_type": "authorization_code",
            "code": params["code"],
            "redirect_uri": pending["redirect_uri"],
            "client_id": pending["client_id"],
            "code_verifier": pending["verifier"],
            "resource": pending["resource"],
        },
    )
    stored = {
        key: pending[key] for key in ("mcp_url", "client_id", "resource", "token_endpoint")
    }
    _save_tokens(stored, tokens)
    ENV.pending_path().unlink(missing_ok=True)
    return status()


def login(*, read_only: bool = False, open_browser: bool = True, timeout: int = 300) -> dict[str, Any]:
    """Open the browser and wait for the redirect on the local port."""
    received: list[str] = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            if urlsplit(self.path).path != "/callback":
                self.send_error(404)
                return
            received.append(self.path)
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Namecheap answered. Close this tab and return to the terminal.\n")

        def log_message(self, *_: Any) -> None:
            """Keep the authorization code out of the logs."""

    try:
        server = HTTPServer(("127.0.0.1", ENV.oauth_port()), Handler)
    except OSError as exc:
        raise AuthError(f"port {ENV.oauth_port()} is busy; change NAMECHEAP_OAUTH_PORT") from exc
    with server:
        url = start(read_only=read_only)
        print(f"Sign in to Namecheap:\n{url}", file=sys.stderr, flush=True)
        if open_browser:
            webbrowser.open(url)
        deadline = time.monotonic() + timeout
        while not received:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise AuthError(f"no sign-in after {timeout}s; run it again")
            server.timeout = remaining
            server.handle_request()
    return finish(received[0])


def _token_request(endpoint: str, form: dict[str, str]) -> dict[str, Any]:
    try:
        tokens = http_client().post(_https(endpoint), data=form, expect_json=True)
    except HttpError as exc:
        body = exc.body if isinstance(exc.body, dict) else {}
        reason = body.get("error_description") or body.get("error") or f"HTTP {exc.status}"
        raise AuthError(f"Namecheap refused the token request: {reason}") from exc
    if not isinstance(tokens, dict) or not tokens.get("access_token"):
        raise AuthError("Namecheap returned no access token")
    return tokens


def _save_tokens(stored: dict[str, Any], tokens: dict[str, Any]) -> dict[str, Any]:
    data = {
        **stored,
        "access_token": tokens["access_token"],
        "refresh_token": tokens.get("refresh_token") or stored.get("refresh_token"),
        "scope": tokens.get("scope") or stored.get("scope"),
        "expires_at": int(time.time()) + int(tokens.get("expires_in", 3600)),
    }
    _write_private(ENV.token_path(), data)
    return data


def _load() -> dict[str, Any]:
    stored = _read(ENV.token_path())
    if stored is None:
        raise AuthError("not signed in; run: auth login")
    if stored["mcp_url"] != ENV.mcp_url():
        raise AuthError(f"signed in to {stored['mcp_url']}, not {ENV.mcp_url()}; run: auth login")
    return stored


def access_token(*, rejected: str | None = None) -> str:
    """Valid access token; refreshes when expired or when *rejected* is still current."""
    stored = _load()
    fresh = stored["expires_at"] - EXPIRY_MARGIN > time.time()
    if fresh and stored["access_token"] != rejected:
        return stored["access_token"]
    if not stored.get("refresh_token"):
        raise AuthError("session expired; run: auth login")
    try:
        tokens = _token_request(
            stored["token_endpoint"],
            {
                "grant_type": "refresh_token",
                "refresh_token": stored["refresh_token"],
                "client_id": stored["client_id"],
                "resource": stored["resource"],
            },
        )
    except AuthError as exc:
        # A parallel command may have rotated the refresh token first.
        latest = _load()
        if latest["access_token"] != stored["access_token"]:
            return latest["access_token"]
        raise AuthError(f"{exc}; run: auth login") from exc
    return _save_tokens(stored, tokens)["access_token"]


def status() -> dict[str, Any]:
    """Sign-in state, without any secret."""
    path = ENV.token_path()
    stored = _read(path)
    out: dict[str, Any] = {
        "signed_in": bool(stored and stored["mcp_url"] == ENV.mcp_url()),
        "mcp_url": ENV.mcp_url(),
        "token_path": str(path),
    }
    if stored:
        out["scope"] = stored.get("scope")
        out["access_token_expires_in"] = max(0, stored["expires_at"] - int(time.time()))
        out["can_refresh"] = bool(stored.get("refresh_token"))
    return out


def logout() -> dict[str, Any]:
    for path in (ENV.token_path(), ENV.pending_path()):
        path.unlink(missing_ok=True)
    return {
        "signed_in": False,
        "note": "Local tokens deleted. Access is not revoked on the Namecheap side.",
    }
