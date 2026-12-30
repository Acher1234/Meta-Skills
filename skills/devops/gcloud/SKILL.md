---
name: gcloud
description: >-
  Google Cloud via the gcloud CLI — projects, IAM, Compute Engine, Cloud Run, GKE, Cloud Storage,
  Cloud SQL, Functions, Pub/Sub, Logging, Secret Manager, Artifact Registry, Cloud Build and every
  other GA gcloud group (133 groups, 5974 commands documented). Sign-in without a local browser.
  Use when the user mentions Google Cloud, GCP, gcloud, or invokes /gcloud.
disable-model-invocation: true
---

### TO COPY

# gcloud

Google Cloud CLI. Credentials and config live in `{SKILL_PATH}/.gcloud/` (never commit it).

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
export CLOUDSDK_CONFIG="{SKILL_PATH}/.gcloud" CLOUDSDK_CORE_DISABLE_PROMPTS=1
gcloud --version | head -1 && gcloud auth list --format="value(account)" --filter=status:ACTIVE
```

PowerShell (Windows):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
$env:CLOUDSDK_CONFIG = "{SKILL_PATH}/.gcloud"; $env:CLOUDSDK_CORE_DISABLE_PROMPTS = "1"
gcloud --version | Select-Object -First 1; gcloud auth list --format="value(account)" --filter=status:ACTIVE
```

No active account → sign in: library `docs/auth.md`. Which doc to open: library `SKILL.md` below.

##### END TO COPY

# gcloud — router

Library: `~/.meta-skills/skills/devops/gcloud/` (paths below are relative to it).
**Generated for gcloud 596.0.2.** On another version a missing command or flag is expected:
trust `gcloud <group> <command> --help`.

## Answer a Google Cloud request

1. Load the environment (Working directory block). No account → `docs/auth.md`.
2. Read `docs/shared.md` once: project / region, output formats, safety rules.
3. Open `docs/<group>/index.md` (group list: `docs/groups.md`) → the resource file → the command:
   synopsis, official examples, key flags, other flag names.
4. ⚠️ commands change or delete resources and may cost money: show the command, get the user's OK.

## Main groups

| Need | Group (`docs/<group>/index.md`) |
|------|------|
| Sign-in, accounts, tokens | `auth`, `config` (project, region, configurations) |
| Projects, org, folders, billing | `projects`, `organizations`, `resource-manager`, `billing` |
| Enable APIs, quotas | `services`, `quotas` |
| Permissions, service accounts | `iam` |
| VMs, disks, networks, firewall, SSH | `compute` |
| Containers: serverless / Kubernetes | `run`, `container` (GKE) |
| Functions, App Engine | `functions`, `app` |
| Files and buckets | `storage` |
| Databases | `sql`, `spanner`, `firestore`, `alloydb`, `bigtable`, `redis`, `memorystore` |
| Messaging, scheduling | `pubsub`, `tasks`, `scheduler`, `workflows`, `eventarc` |
| Logs, metrics | `logging`, `monitoring` |
| Secrets, keys, certificates | `secrets`, `kms`, `certificate-manager`, `privateca` |
| Build and ship | `builds`, `artifacts`, `deploy` |
| DNS, domains | `dns`, `domains` |
| AI | `ai`, `ml`, `colab`, `vector-search` |
| BigQuery | not gcloud: the bundled `bq` CLI (`bq help`) |

Everything else: `docs/groups.md`.

## Sign-in

`docs/auth.md`: the user runs `gcloud auth login --no-launch-browser` in their terminal, opens the
link on any device and pastes the code back. No code of this skill runs: gcloud keeps its own login.
Service account for CI, Application Default Credentials for client libraries.

Provenance and refresh: [ORIGIN.md](ORIGIN.md) · design: [arch.md](arch.md).
