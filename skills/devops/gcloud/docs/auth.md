# gcloud — sign-in

Credentials live in `$CLOUDSDK_CONFIG` (`<registered skill dir>/.gcloud`, set by the Working directory block),
so this skill never touches the user's own `~/.config/gcloud`. Never print access tokens.

Install once per machine if `gcloud` is missing: https://cloud.google.com/sdk/docs/install
(then `gcloud components install <name>` for extras such as `gke-gcloud-auth-plugin`).

## 1. No browser on this machine (default) — `--no-launch-browser`

`gcloud auth login` is interactive (it waits for a code on stdin): never start it yourself. Ask the
user to run it in their own terminal, with `CLOUDSDK_CONFIG_VALUE` = the exact `CLOUDSDK_CONFIG` path
of the registered Working directory block (Claude Code: prefix with `!` so it runs in the session):

```bash
CLOUDSDK_CONFIG="CLOUDSDK_CONFIG_VALUE" gcloud auth login --no-launch-browser
```

```powershell
$env:CLOUDSDK_CONFIG = "CLOUDSDK_CONFIG_VALUE"; gcloud auth login --no-launch-browser
```

gcloud prints a Google link: the user opens it on any device, signs in, and pastes the code Google
shows back into that same terminal. Check with `gcloud auth list`.

- Client libraries / Terraform also need Application Default Credentials: same, with
  `gcloud auth application-default login --no-launch-browser`.
- Sign out: `gcloud auth revoke --all` (⚠️ confirm first).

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
| `Reauthentication required` / `invalid_grant` | ask the user to sign in again (mode 1) |
| `PERMISSION_DENIED` / `403` | missing IAM role: tell the user which permission, don't retry |
| `API [x.googleapis.com] not enabled` | ⚠️ `gcloud services enable x.googleapis.com` after the user's OK |
| `The project property is set to the empty string` | `gcloud config set project PROJECT_ID` |
