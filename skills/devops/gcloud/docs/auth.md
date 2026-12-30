# gcloud — sign-in

Credentials live in `$CLOUDSDK_CONFIG` (= `{SKILL_PATH}/.gcloud`, set by the Working directory block),
so this skill never touches the user's own `~/.config/gcloud`. Never print access tokens.

Install once per machine if `gcloud` is missing: https://cloud.google.com/sdk/docs/install
(then `gcloud components install <name>` for extras such as `gke-gcloud-auth-plugin`).

## 1. No browser on this machine (default) — `--no-launch-browser`

```bash
~/.meta-skills/.venv/bin/python ~/.meta-skills/skills/devops/gcloud/scripts/login.py start
# → {"status":"waiting","auth_url":"https://accounts.google.com/…"}  send auth_url to the user
# the user signs in on any device; Google shows a verification code; they paste it to you
~/.meta-skills/.venv/bin/python ~/.meta-skills/skills/devops/gcloud/scripts/login.py code <CODE>
# → {"status":"authenticated"}
```

- The link is valid ~10 min, for one code. `expired` / `error` → run `start` again.
- `start --adc` does the same for Application Default Credentials (`gcloud auth application-default
  login`): needed by client libraries and Terraform, not by `gcloud` itself.
- `login.py status` lists accounts; `login.py logout` revokes them all.
- PowerShell: `& "$HOME/.meta-skills/.venv/Scripts/python.exe" "$HOME/.meta-skills/skills/devops/gcloud/scripts/login.py" start`.

After sign-in set the defaults (stored in `$CLOUDSDK_CONFIG`):

```bash
gcloud projects list --format="value(projectId)"
gcloud config set project PROJECT_ID
gcloud config set compute/region europe-west1 && gcloud config set run/region europe-west1
```

## 2. Browser shared over CDP (planned, with AI-Login)

AI-Login will let the user see the agent's Chrome. Then run the normal flow (`gcloud auth login`,
localhost redirect, opens the local Chrome) and share that Chrome over CDP so the user completes the
Google sign-in remotely. Not available yet: use mode 1.

## Service account (CI, bots without a user)

```bash
gcloud auth activate-service-account --key-file=KEY.json   # key file outside any repo
gcloud auth list
```

Prefer impersonation over key files when a user account is signed in:
`--impersonate-service-account=SA_EMAIL` on any command.

## Errors

| Message | Fix |
|---------|-----|
| `You do not currently have an active account` | sign in (mode 1) |
| `Reauthentication required` / `invalid_grant` | `login.py start` again |
| `PERMISSION_DENIED` / `403` | missing IAM role: tell the user which permission, don't retry |
| `API [x.googleapis.com] not enabled` | ⚠️ `gcloud services enable x.googleapis.com` after the user's OK |
| `The project property is set to the empty string` | `gcloud config set project PROJECT_ID` |
