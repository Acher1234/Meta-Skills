---
name: namecheap
description: >-
  Namecheap domains and DNS with plain curl calls to the official Namecheap MCP
  server (browser sign-in, no paid API key): list domains, check availability,
  checkout link, DNS records, nameservers, contacts. Use when the user mentions
  Namecheap or invokes /namecheap_*.
disable-model-invocation: true
---

### TO COPY

# namecheap

Per-workspace registration slice. Tokens live in `{SKILL_PATH}/`.

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
ls "$CURRENT_SKILL_DIRECTORY/namecheap_header.txt"   # missing = not signed in
```

PowerShell (Windows; run the other commands in Git Bash):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
Get-Item "$env:CURRENT_SKILL_DIRECTORY/namecheap_header.txt"   # missing = not signed in
```

##### END TO COPY

# namecheap

No code and no MCP to install: each action is one `curl` POST to Namecheap's official server.
Needs `curl` (7.76+), `jq`, `openssl`. Export `CURRENT_SKILL_DIRECTORY` in every new shell.

## Call shape

Only `name` and `arguments` change:

```bash
curl -sS https://connector-mcp.namecheap.com/mcp \
  -H @"$CURRENT_SKILL_DIRECTORY/namecheap_header.txt" \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"<TOOL>","arguments":{<ARGS>}}}' \
  | jq '.result.structuredContent // .'
```

The header file holds the token, so it never appears in a command. If a value contains `'`, put the
JSON in a file and use `-d @file.json`.

| Response | Meaning |
|----------|---------|
| `{"items":[…],"total":2}` | Success: the tool's data |
| `{"error":{"code":"business.notFound","detail":"This domain is not in this account."}}` | Refused; `validationErrors` lists bad arguments |
| `{"jsonrpc":"2.0","error":{"code":-32001,"message":"Authorization is wrong or not provided."},"id":null}` | Token expired (20 min): **refresh**, then repeat |
| `{"jsonrpc":"2.0","id":1,"error":{"code":-32602,"message":"Tool … not found"}}` | Wrong name, or signed in with read access only |

## Index — read the file before the first call

| File (`command.md/`) | Slash | Tools |
|------|-------|-------|
| [`namecheap-auth`](command.md/namecheap-auth.command.md) | `/namecheap_auth` | Sign in, refresh, sign out |
| [`namecheap-domains`](command.md/namecheap-domains.command.md) | `/namecheap_domains` | `domains_list`, `domains_check_availability`, `domain_purchase_link` ✋, `domain_set_nameservers` ✋ |
| [`namecheap-dns`](command.md/namecheap-dns.command.md) | `/namecheap_dns` | `dns_records_get`, `dns_records_save` ✋, `dns_records_delete` ✋ |
| [`namecheap-contacts`](command.md/namecheap-contacts.command.md) | `/namecheap_contacts` | `contacts_list`, `contacts_get`, `contacts_save` ✋, `domain_set_contacts` ✋ |

Full schema of any tool: call `catalog_discover` with `{"query":"<TOOL>","limit":1}`.

## Safety rules

- ✋ = change. Nothing blocks it technically: **show the exact arguments to the user and wait for their
  approval before sending**.
- Nameserver changes move all the domain's traffic; DNS deletions cannot be undone.
- After a timeout or `infrastructure.serviceUnavailable` on a change, read the current state before
  retrying: it may have been applied.
- Never print `namecheap_header.txt` or `namecheap_*.json`, never use `curl -v`, never ask for the
  Namecheap password.
