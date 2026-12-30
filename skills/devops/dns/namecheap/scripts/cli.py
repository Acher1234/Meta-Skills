#!/usr/bin/env python3
"""Namecheap CLI over the official Namecheap MCP server (OAuth, no API key)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import requests  # noqa: E402
from common.http import HttpError  # noqa: E402

import oauth  # noqa: E402
from client import McpError, NamecheapMcp  # noqa: E402
from skill_env import ENV  # noqa: E402

READ_TOOLS = {
    "catalog_discover",
    "catalog_execute_read",
    "contacts_get",
    "contacts_list",
    "dns_records_get",
    "domains_check_availability",
    "domains_list",
}
EXIT_ERROR = 1
EXIT_CONFIRM = 3


def _print(data: Any) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))


def _run(tool: str, arguments: dict[str, Any], *, yes: bool = False) -> int:
    """Call *tool*; anything not known to be read-only needs --yes."""
    arguments = {key: value for key, value in arguments.items() if value is not None}
    if tool not in READ_TOOLS and not yes:
        _print(
            {
                "status": "confirmation_required",
                "sent": False,
                "tool": tool,
                "arguments": arguments,
                "next": "Show this to the user; after approval, repeat with --yes.",
            }
        )
        return EXIT_CONFIRM
    _print(NamecheapMcp().call(tool, arguments))
    return 0


def _json_arg(raw: str) -> Any:
    """Inline JSON, @file, or - for stdin."""
    try:
        if raw == "-":
            raw = sys.stdin.read()
        elif raw.startswith("@"):
            raw = Path(raw[1:]).expanduser().read_text(encoding="utf-8")
        return json.loads(raw)
    except (OSError, ValueError) as exc:
        raise argparse.ArgumentTypeError(f"invalid JSON: {exc}") from exc


def _json_object(raw: str) -> dict[str, Any]:
    value = _json_arg(raw)
    if not isinstance(value, dict):
        raise argparse.ArgumentTypeError("expected a JSON object")
    return value


def _json_records(raw: str) -> list[dict[str, Any]]:
    value = _json_arg(raw)
    records = value if isinstance(value, list) else [value]
    if not records or not all(isinstance(r, dict) and r.get("type") and r.get("name") for r in records):
        raise argparse.ArgumentTypeError("expected records with at least type and name")
    return records


def cmd_env(_: argparse.Namespace) -> int:
    path = ENV.env_path()
    _print(
        {
            "env_path": str(path),
            "exists": path.is_file(),
            "mcp_url": ENV.mcp_url(),
            "CURRENT_SKILL_DIRECTORY": str(ENV.env_cred().workspace),
        }
    )
    return 0


def cmd_auth(args: argparse.Namespace) -> int:
    if args.action == "login":
        _print(
            oauth.login(
                read_only=args.read_only,
                open_browser=not args.no_browser,
                timeout=args.timeout,
            )
        )
    elif args.action == "start":
        _print(
            {
                "open": oauth.start(read_only=args.read_only),
                "next": "After approval the browser lands on a 127.0.0.1 page that may not load. "
                "Copy its full URL and run: auth finish '<url>'",
            }
        )
    elif args.action == "finish":
        _print(oauth.finish(args.url))
    elif args.action == "status":
        _print(oauth.status())
    else:
        _print(oauth.logout())
    return 0


def cmd_tools(args: argparse.Namespace) -> int:
    tools = NamecheapMcp().list_tools()
    if not args.full:
        tools = [{"name": t["name"], "title": t.get("title")} for t in tools]
    _print({"tools": tools})
    return 0


def cmd_discover(args: argparse.Namespace) -> int:
    return _run("catalog_discover", {"query": args.query, "limit": args.limit})


def cmd_call(args: argparse.Namespace) -> int:
    return _run(args.tool, args.args, yes=args.yes)


def cmd_domain_list(args: argparse.Namespace) -> int:
    return _run("domains_list", {"take": args.take, "skip": args.skip, "orderBy": args.order_by})


def cmd_domain_get(args: argparse.Namespace) -> int:
    return _run("domains_list", {"domain": args.domain})


def cmd_domain_check(args: argparse.Namespace) -> int:
    return _run("domains_check_availability", {"domains": args.domains})


def cmd_domain_buy_link(args: argparse.Namespace) -> int:
    return _run(
        "domain_purchase_link",
        {"domain": args.domain, "autoRenew": False if args.no_auto_renew else None},
        yes=args.yes,
    )


def cmd_domain_nameservers(args: argparse.Namespace) -> int:
    if args.hosts and not 2 <= len(args.hosts) <= 12:
        raise SystemExit("custom nameservers need 2 to 12 hosts")
    return _run(
        "domain_set_nameservers",
        {
            "domainName": args.domain,
            "provider": "custom" if args.hosts else "basic",
            "hosts": args.hosts or None,
        },
        yes=args.yes,
    )


def cmd_dns_list(args: argparse.Namespace) -> int:
    return _run(
        "dns_records_get", {"domainName": args.domain, "take": args.take, "skip": args.skip}
    )


def cmd_dns_save(args: argparse.Namespace) -> int:
    return _run(
        "dns_records_save",
        {"domainName": args.domain, "records": args.records, "force": args.force or None},
        yes=args.yes,
    )


def cmd_dns_delete(args: argparse.Namespace) -> int:
    # dns list output carries ttl and group, which the delete schema does not take.
    records = [{k: v for k, v in r.items() if k not in ("ttl", "group")} for r in args.records]
    return _run(
        "dns_records_delete", {"domainName": args.domain, "records": records}, yes=args.yes
    )


def cmd_contact_list(args: argparse.Namespace) -> int:
    return _run("contacts_list", {"take": args.take, "skip": args.skip})


def cmd_contact_get(args: argparse.Namespace) -> int:
    return _run("contacts_get", {"contactId": args.contact_id})


def _add_yes(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--yes", action="store_true", help="Run it (only after user approval)")


def _add_paging(parser: argparse.ArgumentParser, default: int) -> None:
    parser.add_argument("--take", type=int, default=default)
    parser.add_argument("--skip", type=int, default=0)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Namecheap domains and DNS over the official MCP")
    sub = p.add_subparsers(dest="command", required=True)

    sub.add_parser("env", help="Print the resolved settings").set_defaults(func=cmd_env)

    auth = sub.add_parser("auth", help="Sign in / out")
    auth_sub = auth.add_subparsers(dest="action", required=True)
    login = auth_sub.add_parser("login", help="Open the browser and wait for approval")
    login.add_argument("--no-browser", action="store_true", help="Only print the URL")
    login.add_argument("--timeout", type=int, default=300)
    start = auth_sub.add_parser("start", help="Remote machine: print the sign-in URL")
    for parser in (login, start):
        parser.add_argument("--read-only", action="store_true", help="Ask for read access only")
    finish = auth_sub.add_parser("finish", help="Remote machine: paste the redirect URL")
    finish.add_argument("url")
    auth_sub.add_parser("status", help="Show the sign-in state")
    auth_sub.add_parser("logout", help="Delete the local tokens")
    auth.set_defaults(func=cmd_auth)

    tools = sub.add_parser("tools", help="List the tools exposed by the server")
    tools.add_argument("--full", action="store_true", help="Include descriptions and schemas")
    tools.set_defaults(func=cmd_tools)

    discover = sub.add_parser("discover", help="Search tools and their schemas")
    discover.add_argument("query")
    discover.add_argument("--limit", type=int, default=5)
    discover.set_defaults(func=cmd_discover)

    call = sub.add_parser("call", help="Call any tool by name")
    call.add_argument("tool")
    call.add_argument("--args", type=_json_object, default={}, help="JSON object, @file or -")
    _add_yes(call)
    call.set_defaults(func=cmd_call)

    domain = sub.add_parser("domain", help="Domains").add_subparsers(dest="action", required=True)
    d_list = domain.add_parser("list", help="Owned domains")
    _add_paging(d_list, 100)
    d_list.add_argument("--order-by", help="name, registrationDate, expirationDate; - = descending")
    d_list.set_defaults(func=cmd_domain_list)
    d_get = domain.add_parser("get", help="One owned domain, with nameservers and contacts")
    d_get.add_argument("domain")
    d_get.set_defaults(func=cmd_domain_get)
    d_check = domain.add_parser("check", help="Availability and price")
    d_check.add_argument("domains", nargs="+")
    d_check.set_defaults(func=cmd_domain_check)
    d_buy = domain.add_parser("buy-link", help="Checkout link; charges nothing by itself")
    d_buy.add_argument("domain")
    d_buy.add_argument("--no-auto-renew", action="store_true")
    _add_yes(d_buy)
    d_buy.set_defaults(func=cmd_domain_buy_link)
    d_ns = domain.add_parser("set-nameservers", help="Custom hosts, or --basic for Namecheap DNS")
    d_ns.add_argument("domain")
    group = d_ns.add_mutually_exclusive_group(required=True)
    group.add_argument("--hosts", nargs="+")
    group.add_argument("--basic", action="store_true")
    _add_yes(d_ns)
    d_ns.set_defaults(func=cmd_domain_nameservers)

    dns = sub.add_parser("dns", help="DNS records").add_subparsers(dest="action", required=True)
    r_list = dns.add_parser("list", help="Records of a domain")
    r_list.add_argument("domain")
    _add_paging(r_list, 500)
    r_list.set_defaults(func=cmd_dns_list)
    r_save = dns.add_parser("save", help="Add records or update their TTL")
    r_save.add_argument("--force", action="store_true", help="Skip the conflict check")
    r_save.set_defaults(func=cmd_dns_save)
    r_delete = dns.add_parser("delete", help="Delete exact records")
    r_delete.set_defaults(func=cmd_dns_delete)
    for parser in (r_save, r_delete):
        parser.add_argument("domain")
        parser.add_argument(
            "--records", type=_json_records, required=True, help="JSON record or list, @file or -"
        )
        _add_yes(parser)

    contact = sub.add_parser("contact", help="Saved contacts").add_subparsers(
        dest="action", required=True
    )
    c_list = contact.add_parser("list")
    _add_paging(c_list, 100)
    c_list.set_defaults(func=cmd_contact_list)
    c_get = contact.add_parser("get")
    c_get.add_argument("contact_id")
    c_get.set_defaults(func=cmd_contact_get)

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except oauth.AuthError as exc:
        _print({"error": "auth", "detail": str(exc)})
    except McpError as exc:
        _print({"error": "namecheap", "detail": exc.error})
    except HttpError as exc:
        _print({"error": "http", "status": exc.status, "detail": exc.body})
    except requests.RequestException as exc:
        _print(
            {
                "error": "network",
                "detail": type(exc).__name__,
                "note": "A write may still have been applied: read the current state before retrying.",
            }
        )
    return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
