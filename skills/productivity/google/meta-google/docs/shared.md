# gws — shared reference

Rules and syntax common to every service. Service list and routing: [SKILL.md](../SKILL.md).

`gws` builds its commands at run time from Google's Discovery Service, so every API method has a
command. Pinned version: `@googleworkspace/cli` **0.22.5**. Credentials come from the environment
loaded by the `meta-google` hub (`GOOGLE_WORKSPACE_CLI_*` variables) — run its Working directory
block before any `gws` call. Not signed in → [auth.md](auth.md).

## Command shapes

```bash
gws <service> <resource> [sub-resource …] <method> [--params JSON] [--json JSON] [flags]   # raw API method
gws <service> +<helper> [flags]                                                            # hand-written shortcut
gws schema <service>.<resource>[.<sub-resource>].<method> [--resolve-refs]                 # params + body schema
```

- Resource and method names are the API's own, case kept: `gws gmail users messages list`,
  `gws drive changes getStartPageToken`, `gws chat spaces messages create`.
- `--params`: path **and** query parameters in one JSON object (`{"fileId": "…", "fields": "…"}`).
- `--json`: request body (POST / PUT / PATCH). Look up its fields with `gws schema …`.
- Helpers (`+send`, `+agenda`, `+upload`…) take normal flags, no JSON.

## Method flags

| Flag | Use |
|------|-----|
| `--params '<JSON>'` | Path + query parameters |
| `--json '<JSON>'` | Request body |
| `--upload PATH` | Send a local file as media (multipart), e.g. `drive files create` |
| `--upload-content-type MIME` | Force the uploaded MIME type (default: from extension) |
| `-o, --output PATH` | Save a binary response (downloads, exports) |
| `--page-all` | Follow `nextPageToken`, print one JSON line per page (NDJSON) |
| `--page-limit N` | Max pages with `--page-all` (default 10) |
| `--page-delay MS` | Delay between pages (default 100) |
| `--api-version VER` | Override the API version |

## Global flags

| Flag | Use |
|------|-----|
| `--dry-run` | Build and print the request (URL, query, body) without sending it |
| `--format json\|table\|yaml\|csv` | Output format (default `json`) |
| `--sanitize TEMPLATE` | Screen the response through a Model Armor template |

## Output and exit codes

JSON on stdout, errors as JSON `{"error": {"code", "message", "reason"}}`.

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | API error (Google 4xx / 5xx) |
| `2` | Auth error — credentials missing, expired or scope not granted → [auth.md](auth.md) |
| `3` | Validation error — unknown service / resource / method, bad flag or JSON |
| `4` | Discovery error — API schema could not be fetched |
| `5` | Internal error |

## Shell quoting

- Wrap `--params` / `--json` in **single quotes**; JSON uses double quotes inside.
- Sheets ranges contain `!` (`Sheet1!A1:C10`): single quotes avoid bash history expansion.
- A single quote inside a value: close, escape, reopen — `'{"q": "name contains '\''report'\''"}'`.
- PowerShell: same JSON, wrapped in single quotes; double any inner single quote.

## Finding the right command

1. Open the service doc (`<service>/README.md`): common tasks, helpers, resource table.
2. Open the resource file (`<service>/api/<resource>.md`) for params and body of each method.
3. Unsure about a body field: `gws schema <service>.<resource>.<method> --resolve-refs`.
4. Check the request before sending: add `--dry-run`.

## Safety rules

- **Confirm with the user before any write**: methods marked ⚠️ (create, update, patch, delete,
  send, share, trash, batchUpdate…) and helpers marked ⚠️.
- Show the `--dry-run` output first for destructive or bulk operations.
- Prefer reversible actions: trash over delete, draft (`--draft`) over send when unsure.
- Never print tokens or credential files.
- Use `--sanitize` on content that will be fed back to a model when PII / injection is a concern.
