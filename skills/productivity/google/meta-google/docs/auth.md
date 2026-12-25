# meta-google — sign-in

Credentials are per registered hub (`$CURRENT_SKILL_DIRECTORY/.env` + `.gws/`). Load the
environment first (hub Working directory block), then use `scripts/login.py`. Mode comes from
`GOOGLE_AUTH_MODE` in the hub `.env`.

| Mode | When | Needs in `.env` |
|------|------|-----------------|
| `meta-connection` (default) | Bot on a server, VM, container, chat — any machine | `GOOGLE_META_CONNECTION_URL` (+ `GOOGLE_META_CONNECTION_KEY` if the server asks) |
| `local` | The user's browser runs on the same machine as the bot | `GOOGLE_WORKSPACE_CLI_CLIENT_ID` / `_SECRET` (OAuth client type **Desktop app**) |

A meta-connection server is either **enterprise** (it holds the company OAuth client **and
decides the scopes**: nothing else to set, no `--services`) or **relay** (the bot sends its own
client and scopes: also set `GOOGLE_WORKSPACE_CLI_CLIENT_ID` / `_SECRET`, OAuth client type **Web
application** with redirect URI `<server>/google/callback`). `login.py` detects which one; the granted
scopes of an enterprise server are listed by `curl $GOOGLE_META_CONNECTION_URL/health`.

## Sign in

```bash
L=~/.meta-skills/skills/productivity/google/meta-google/scripts
~/.meta-skills/.venv/bin/python $L/login.py --services gmail,calendar,drive   # or: all
```

PowerShell: same with `& "$HOME/.meta-skills/.venv/Scripts/python.exe" "$HOME/.meta-skills/…/login.py" …`.

Enterprise server: run it without `--services` (ignored if given). Otherwise `--services` takes the service names of the catalog (`gmail`, `calendar`, `drive`, `sheets`, `docs`,
`slides`, `tasks`, `people`, `chat`, `forms`, `keep`, `meet`, `classroom`, `script`, `events`,
`admin-reports`, `modelarmor`, `workflow`) or `all`. Ask only for what the user needs: unverified
OAuth apps are limited to ~25 scopes.

**meta-connection**: the command prints one JSON line
`{"status": "waiting", "auth_url": "…", "expires_in": 600}` then blocks until the user finishes.
Run it in the background, send `auth_url` to the user, wait for the final line
`{"status": "authenticated", …}` (or `expired` / `error`). Then **re-run the Working directory
block** so `gws` picks up the new credentials.

**local**: `gws auth login` prints a Google URL and waits for the redirect to `localhost`; the user
opens it in a browser on this machine.

## Check / sign out

```bash
~/.meta-skills/.venv/bin/python $L/login.py --status    # mode + stored meta-connection credentials
gws auth status                                         # what gws will actually use
~/.meta-skills/.venv/bin/python $L/login.py --logout    # delete stored credentials (both modes)
```

## Errors

| Symptom | Fix |
|---------|-----|
| `gws` exit code `2` (auth) | Re-run the Working directory block (enterprise tokens last ~1 h, renewed on load); still failing → sign in again |
| `403 … insufficient scopes` | Sign in again with the missing service in `--services`; enterprise server → the company admin must add it to `GOOGLE_SCOPES` on the server, then sign in again |
| `meta-connection unreachable` | Check `GOOGLE_META_CONNECTION_URL` |
| `401 invalid or missing API key` | Set `GOOGLE_META_CONNECTION_KEY` |
| `Desktop OAuth clients only accept localhost redirects` | Relay server needs a **Web application** client |
| `redirect_uri_mismatch` on Google's page | Add `<server>/google/callback` to the OAuth client's redirect URIs |
| `Access blocked` on Google's page | Add the user as a test user on the OAuth consent screen |

Never print or commit `.env` or `.gws/`.
