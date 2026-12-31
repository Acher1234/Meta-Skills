# meta-google — sign-in (AI-Login)

Credentials are per registered hub (`$CURRENT_SKILL_DIRECTORY/.env` + `.gws/`). Load the environment
first (hub Working directory block). Mode = `GOOGLE_AUTH_MODE` in the hub `.env`; it must match the
AI-Login server's mode (checked at connection).

| Mode | Who holds the OAuth client | Needs in the hub `.env` |
|------|----------------------------|-------------------------|
| `relay` (default) | the bot: sent to AI-Login for each sign-in | `GOOGLE_AI_LOGIN_URL`, `GOOGLE_WORKSPACE_CLI_CLIENT_ID` / `_SECRET` (type **Web application**, redirect URI `<GOOGLE_AI_LOGIN_URL>/api/google/callback`) |
| `enterprise` | the AI-Login server (company client and scopes) | `GOOGLE_AI_LOGIN_URL` only |
| `local` | the bot, no server: browser on this machine | `GOOGLE_WORKSPACE_CLI_CLIENT_ID` / `_SECRET` (type **Desktop app**) |

Missing value → ask the user to put it in the hub `.env` themselves; never ask for the secret in chat.
Server up? `curl $GOOGLE_AI_LOGIN_URL/api/v1/health` → `{"status":"ok",…}`.

## Sign in

```bash
L=~/.meta-skills/skills/productivity/google/meta-google/scripts
~/.meta-skills/.venv/bin/python $L/login.py --services gmail,calendar,drive   # enterprise: no --services
```

PowerShell: `& "$HOME/.meta-skills/.venv/Scripts/python.exe" "$HOME/.meta-skills/skills/productivity/google/meta-google/scripts/login.py" --services …`.

`--services`: catalog service names (`gmail`, `calendar`, `drive`, `sheets`, `docs`, `slides`, `tasks`,
`people`, `chat`, `forms`, `keep`, `meet`, `classroom`, `script`, `events`, `admin-reports`,
`modelarmor`, `workflow`) or `all`. Ask only for what the user needs.

**relay / enterprise** — run it **in the background**. First line:
`{"status": "waiting", "auth_url": "https://accounts.google.com/…"}` → send `auth_url` to the user
(they open it on any device and accept). The command exits after the sign-in with
`{"status": "authenticated", "scopes": […]}`, or `{"status": "error", …}`. Then **re-run the Working
directory block** so `gws` picks up the credentials. The link works once; closing the command
cancels it.

**local** — `gws auth login` waits for the redirect to `localhost`: browser on this machine only.

## Check / renew / sign out

```bash
~/.meta-skills/.venv/bin/python $L/login.py --status    # mode + stored AI-Login credentials
gws auth status                                         # what gws will actually use
~/.meta-skills/.venv/bin/python $L/login.py --logout    # ⚠️ delete stored credentials
```

Renewal is automatic: relay → `gws` renews with the bot's client; enterprise → each Working
directory run renews through `POST <server>/api/v1/google/refresh` (token ~1 h).

## Errors

| Symptom | Fix |
|---------|-----|
| `server is in X mode, GOOGLE_AUTH_MODE is Y` | Set `GOOGLE_AUTH_MODE=X` in the hub `.env` |
| `AI-Login unreachable` | Check `GOOGLE_AI_LOGIN_URL`, then the health check above |
| `not a Google OAuth client id` / `Unsupported Google scope` (close `4400`) | Fix the client id (`….apps.googleusercontent.com`) or `--services` |
| `access_denied` (close `4502`) | The user refused: ask, then sign in again |
| `redirect_uri_mismatch` on Google's page | Add `<GOOGLE_AI_LOGIN_URL>/api/google/callback` to the Web client's redirect URIs |
| `Access blocked` on Google's page | Add the user as a test user on the OAuth consent screen |
| `gws` exit code `2` | Re-run the Working directory block; still failing → sign in again |
| `403 … insufficient scopes` | Sign in again with the missing service; enterprise → the admin adds it to `AI_LOGIN_GOOGLE_SCOPES` |
| refresh `invalid_grant` | Access removed or expired: sign in again |

Never print or commit `.env` or `.gws/`.
