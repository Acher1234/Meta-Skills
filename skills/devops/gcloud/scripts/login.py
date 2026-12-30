"""gcloud sign-in without a browser on this machine (`--no-launch-browser`), in two agent-friendly steps.

    python login.py start [--adc]     # prints {"auth_url": …}: send it to the user
    python login.py code <CODE>       # the code Google shows after sign-in → finishes the login
    python login.py status | logout

`start` launches a detached worker that keeps the `gcloud auth login` process alive (the code is
bound to that process), so `code` can be run later from another shell. JSON on stdout.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

TIMEOUT = 600  # seconds the worker waits for the code


def emit(**data) -> None:
    print(json.dumps(data))


def gcloud() -> str:
    path = shutil.which("gcloud")
    if not path:
        raise SystemExit("gcloud not found on PATH — install the Google Cloud CLI (docs/auth.md)")
    return path


def state_dir() -> Path:
    config = os.environ.get("CLOUDSDK_CONFIG")
    if not config:
        raise SystemExit("CLOUDSDK_CONFIG is not set: run the skill's Working directory block first")
    path = Path(config) / "meta-login"
    path.mkdir(parents=True, exist_ok=True)
    return path


def read(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def worker(adc: bool) -> int:
    """Run gcloud, publish the URL, wait for the code file, feed it to gcloud, publish the result."""
    d = state_dir()
    cmd = [gcloud(), "auth", *(["application-default"] if adc else []), "login", "--no-launch-browser"]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    out = ""
    while "verification code" not in out and proc.poll() is None:
        out += proc.stdout.read(1)
    url = re.search(r"https://\S+", out)
    (d / "state.json").write_text(json.dumps({"auth_url": url.group(0) if url else None, "pid": os.getpid()}))
    deadline = time.time() + TIMEOUT
    code_file = d / "code"
    while proc.poll() is None and not code_file.exists() and time.time() < deadline:
        time.sleep(1)
    if not code_file.exists():
        proc.kill()
        (d / "result.json").write_text(json.dumps({"status": "expired", "output": out[-500:]}))
        return 1
    code = code_file.read_text().strip()
    code_file.unlink()
    rest, _ = proc.communicate(code + "\n", timeout=120)
    status = "authenticated" if proc.returncode == 0 else "error"
    (d / "result.json").write_text(json.dumps({"status": status, "output": rest.strip()[-500:]}))
    return proc.returncode


def start(adc: bool) -> int:
    d = state_dir()
    for name in ("state.json", "result.json", "code"):
        (d / name).unlink(missing_ok=True)
    args = [sys.executable, os.path.abspath(__file__), "_worker", *(["--adc"] if adc else [])]
    flags = {"creationflags": 0x00000008 | 0x00000200} if os.name == "nt" else {"start_new_session": True}
    subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **flags)
    for _ in range(60):
        state = read(d / "state.json")
        if state:
            if not state.get("auth_url"):
                emit(status="error", error="gcloud printed no sign-in URL", result=read(d / "result.json"))
                return 1
            emit(status="waiting", auth_url=state["auth_url"], expires_in=TIMEOUT,
                 message="Send auth_url to the user; after sign-in Google shows a code: run `login.py code <CODE>`.")
            return 0
        time.sleep(1)
    emit(status="error", error="gcloud did not start in 60 s")
    return 1


def finish(code: str) -> int:
    d = state_dir()
    if not read(d / "state.json"):
        raise SystemExit("no pending sign-in: run `login.py start` first")
    (d / "code").write_text(code)
    for _ in range(150):
        result = read(d / "result.json")
        if result:
            for name in ("state.json", "result.json"):
                (d / name).unlink(missing_ok=True)
            emit(**result)
            return 0 if result["status"] == "authenticated" else 1
        time.sleep(1)
    emit(status="error", error="no answer from gcloud in 150 s")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="gcloud sign-in with --no-launch-browser (two steps)")
    parser.add_argument("action", choices=["start", "code", "status", "logout", "_worker"])
    parser.add_argument("value", nargs="?", help="the verification code (action: code)")
    parser.add_argument("--adc", action="store_true", help="Application Default Credentials (client libraries)")
    args = parser.parse_args()
    if args.action == "_worker":
        return worker(args.adc)
    if args.action == "start":
        return start(args.adc)
    if args.action == "code":
        if not args.value:
            raise SystemExit("usage: login.py code <CODE>")
        return finish(args.value)
    if args.action == "logout":
        return subprocess.call([gcloud(), "auth", "revoke", "--all", "--quiet"])
    out = subprocess.run([gcloud(), "auth", "list", "--format=json"], capture_output=True, text=True)
    accounts = json.loads(out.stdout or "[]")
    emit(accounts=[a["account"] for a in accounts], active=next((a["account"] for a in accounts
                                                                if a.get("status") == "ACTIVE"), None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
