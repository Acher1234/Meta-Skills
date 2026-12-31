---
name: meta-google
description: >-
  Google Workspace hub via the gws CLI — Gmail, Calendar, Drive, Sheets, Docs, Slides, Tasks,
  Contacts, Chat, Forms, Keep, Meet, Classroom, Apps Script, Events, Admin reports, Model Armor.
  Loads credentials for every google-* sub-skill and routes to the right command doc. Use when the
  user mentions Google Workspace or a Google service, or invokes /meta-google.
disable-model-invocation: true
---

### TO COPY

# meta-google

Google Workspace hub: loads the environment for every `google-*` sub-skill.
Credentials live in `{SKILL_PATH}/.env` and `{SKILL_PATH}/.gws/` (never commit them).

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
eval "$(~/.meta-skills/.venv/bin/python ~/.meta-skills/skills/productivity/google/meta-google/scripts/skill_env.py)"
export PATH="$HOME/.meta-skills/skills/productivity/google/meta-google/node_modules/.bin:$PATH"
```

PowerShell (Windows):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
& "$HOME/.meta-skills/.venv/Scripts/python.exe" "$HOME/.meta-skills/skills/productivity/google/meta-google/scripts/skill_env.py" --shell powershell | Out-String | Invoke-Expression
$env:PATH = "$HOME/.meta-skills/skills/productivity/google/meta-google/node_modules/.bin;$env:PATH"
```

Then run `gws …` directly. Which doc to open: library `SKILL.md` below.

##### END TO COPY

### TO COPY SUB-SKILL
---
name: {SUB_ID}
description: >-
  {SUB_DESCRIPTION}
disable-model-invocation: true
---

# {SUB_ID}

Before any `gws` command, load the environment: run the Working directory block of the
meta-google hub `{META_SKILL_PATH}/SKILL.md` (once per shell).

Then read, in order:

1. `~/.meta-skills/skills/productivity/google/meta-google/docs/shared.md` — syntax, flags, safety rules
2. `~/.meta-skills/skills/productivity/google/meta-google/docs/{SUB_DOC}` — common tasks, helpers, every API method

Confirm with the user before any command marked ⚠️ (write).
##### END TO COPY SUB-SKILL

# meta-google — router

Library: `~/.meta-skills/skills/productivity/google/meta-google/` (paths below are relative to it).

## Answer a Google request

1. Load the environment (hub Working directory block). Not signed in → `docs/auth.md`.
2. Read `docs/shared.md` once: command shapes, flags, exit codes, quoting, safety rules.
3. Pick the service in the catalog → open its `docs/<service>/index.md`: common tasks, helper list,
   resource table.
4. Open only the file you need from that index: `helpers/<name>.md` (`+` shortcut) or
   `api/<resource>.md` (every method with params, body, scopes; large resources split per method).
5. Writes (⚠️): show `--dry-run`, get the user's OK, then run.

## Sub-skills catalog

Each row is one installable sub-skill (generic `TO COPY SUB-SKILL` slice above, `{SUB_DOC}` and
`{SUB_DESCRIPTION}` from the row). The hub `meta-google` is always installed with them.

| Sub-skill | `{SUB_DOC}` | `{SUB_DESCRIPTION}` |
|-----------|-------------|---------------------|
| `google-auth` | `auth.md` | Sign in to Google for every google-* sub-skill through AI-Login (relay or enterprise server) or a local browser. Use when gws exits with code 2, no account is signed in, or the user asks to connect a Google account. |
| `google-gmail` | `gmail/index.md` | Gmail via gws — search, read, send, reply, forward, drafts, labels, filters, vacation, settings. Use when the user mentions email or Gmail. |
| `google-calendar` | `calendar/index.md` | Google Calendar via gws — agenda, create / move / delete events, attendees, free/busy, calendars. Use for meetings, events or schedules. |
| `google-drive` | `drive/index.md` | Google Drive via gws — search, upload, download, export, folders, sharing, comments, shared drives. Use for Drive files or folders. |
| `google-sheets` | `sheets/index.md` | Google Sheets via gws — read, write, append rows, create spreadsheets, tabs, formatting. Use for spreadsheets. |
| `google-docs` | `docs/index.md` | Google Docs via gws — read, create, append and edit documents. Use for Google Docs. |
| `google-slides` | `slides/index.md` | Google Slides via gws — read, create and edit presentations and slides. Use for presentations. |
| `google-tasks` | `tasks/index.md` | Google Tasks via gws — task lists, add / complete / move tasks. Use for to-dos and tasks. |
| `google-contacts` | `people/index.md` | Google Contacts (People API) via gws — list, search, create, update contacts and groups, company directory. Use for contacts. |
| `google-chat` | `chat/index.md` | Google Chat via gws — spaces, messages, threads, members, reactions. Use for Google Chat. |
| `google-forms` | `forms/index.md` | Google Forms via gws — create forms, add questions, read responses. Use for forms or surveys. |
| `google-keep` | `keep/index.md` | Google Keep via gws — list, create, read notes (Workspace accounts). Use for Keep notes. |
| `google-meet` | `meet/index.md` | Google Meet via gws — create meeting links, past conferences, participants, transcripts. Use for Meet. |
| `google-classroom` | `classroom/index.md` | Google Classroom via gws — courses, students, teachers, coursework, submissions, announcements. Use for Classroom. |
| `google-apps-script` | `script/index.md` | Apps Script via gws — projects, source files, push, deployments, run functions. Use for Apps Script. |
| `google-events` | `events/index.md` | Workspace Events via gws — subscribe to Chat / Meet / Drive changes and stream them. Use for event subscriptions. |
| `google-admin-reports` | `admin-reports/index.md` | Workspace Admin reports via gws — audit logs (logins, Drive, admin) and usage reports. Use for admin audits. |
| `google-modelarmor` | `modelarmor/index.md` | Model Armor via gws — screen prompts and model responses with a safety template. Use for content safety checks. |
| `google-workflow` | `workflow/index.md` | Cross-service Google shortcuts via gws — standup report, meeting prep, email to task, weekly digest, file announce. |

## Install

Registration (hub + chosen sub-skills): `~/.meta-skills/meta-skill-doc/installer/register.md` →
*Meta-skill hub*. First run on the machine:

```bash
cd ~/.meta-skills/skills/productivity/google/meta-google
~/.meta-skills/install.sh pip init . && ~/.meta-skills/install.sh npm init .
```

## Sign-in

`docs/auth.md` (sub-skill `google-auth`): AI-Login modes `relay` (default) / `enterprise`, or
`local`; `scripts/login.py --services …`. Read it when not signed in or when `gws` exits with code `2`.
Server: AI-Login, https://github.com/Acher1234/AI-Login.

Provenance and refresh: [ORIGIN.md](ORIGIN.md).
