---
name: namecheap
description: >-
  Namecheap domains and DNS through the official Namecheap MCP server (browser
  sign-in, no paid API key): list domains, check availability, checkout link,
  DNS records, nameservers, contacts. Use when the user mentions Namecheap or
  invokes /namecheap_*.
disable-model-invocation: true
---

### TO COPY

# namecheap

Per-workspace registration slice. Tokens live in `{SKILL_PATH}/namecheap_token.json`.

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
~/.meta-skills/.venv/bin/python ~/.meta-skills/skills/devops/dns/namecheap/scripts/cli.py auth status
```

PowerShell (Windows):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
& "$HOME/.meta-skills/.venv/Scripts/python.exe" "$HOME/.meta-skills/skills/devops/dns/namecheap/scripts/cli.py" auth status
```

##### END TO COPY

# namecheap

CLI over Namecheap's official MCP server ([`ORIGIN.md`](ORIGIN.md)). JSON on stdout.

Run from `~/.meta-skills/skills/devops/dns/namecheap/` with `~/.meta-skills/.venv/bin/python`.
First time: `~/.meta-skills/install.sh pip init .`. `.env` is optional (see `.env.example`).

## Sign in (once)

- Same machine: `python scripts/cli.py auth login` opens the browser; the user signs in and approves.
- Remote / headless: `auth start` prints a URL. After approval the user copies the final
  `http://127.0.0.1…` URL (the page may not load), then `auth finish '<url>'`.
- Add `--read-only` to `login` / `start` to ask for read access only.

The session refreshes itself. Never ask for the user's Namecheap password; never print the token file.

## Commands

Prefix: `python scripts/cli.py`. ✋ = change, needs `--yes`.

| Slash | CLI |
|-------|-----|
| `/namecheap_auth` | `auth login\|start\|finish\|status\|logout` |
| `/namecheap_domain_list` | `domain list [--take N] [--skip N] [--order-by expirationDate]` |
| `/namecheap_domain_get` | `domain get DOMAIN` (nameservers, contacts) |
| `/namecheap_domain_check` | `domain check DOMAIN…` (max 20, with price) |
| `/namecheap_domain_buy-link` | `domain buy-link DOMAIN [--no-auto-renew]` ✋ |
| `/namecheap_domain_set-nameservers` | `domain set-nameservers DOMAIN --hosts NS1 NS2 \| --basic` ✋ |
| `/namecheap_dns_list` | `dns list DOMAIN` |
| `/namecheap_dns_save` | `dns save DOMAIN --records JSON [--force]` ✋ |
| `/namecheap_dns_delete` | `dns delete DOMAIN --records JSON` ✋ |
| `/namecheap_contact_list` | `contact list`, `contact get ID` |
| `/namecheap_call` | `call TOOL --args JSON` (✋ unless read-only) — any other tool |
| `/namecheap_discover` | `discover "words"` / `tools [--full]` — find tools and schemas |

Before `dns save` / `dns delete`, read [`command.md/namecheap-dns.command.md`](command.md/namecheap-dns.command.md)
(record fields, MX, how to change a value).

## Safety rules

- Without `--yes`, a change is **not sent**: the CLI prints it and exits 3. Show it to the user and add
  `--yes` only after they approve that exact change.
- `set-nameservers` moves all the domain's traffic; DNS deletions cannot be undone.
- After a timeout or `serviceUnavailable` on a change, read the current state before retrying.
- `buy-link` charges nothing; the user pays on namecheap.com. Before giving a second link, run
  `domain get` to check the first purchase did not go through.
- The default server cannot charge the account. The other one (`.env.example`) has `domain_register`,
  which **spends money**: the user must approve the exact price first.
