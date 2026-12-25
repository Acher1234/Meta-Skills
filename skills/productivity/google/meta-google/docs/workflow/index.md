# Workflows (cross-service) — `gws workflow`

Helper-only service: ready-made multi-service actions (calendar + tasks + gmail + drive + chat). No raw API methods.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Standup summary:

```bash
gws workflow +standup-report
```

Prepare next meeting:

```bash
gws workflow +meeting-prep
```

Email → task:

```bash
gws workflow +email-to-task --message-id MESSAGE_ID
```

Weekly digest:

```bash
gws workflow +weekly-digest
```

## Good to know

- Alias: `gws wf …`.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws workflow +email-to-task` | ⚠️ | Convert a Gmail message into a Google Tasks entry. | [helpers/email-to-task.md](helpers/email-to-task.md) |
| `gws workflow +file-announce` | ⚠️ | Announce a Drive file in a Chat space. | [helpers/file-announce.md](helpers/file-announce.md) |
| `gws workflow +meeting-prep` |  | Prepare for your next meeting: agenda, attendees, and linked docs. | [helpers/meeting-prep.md](helpers/meeting-prep.md) |
| `gws workflow +standup-report` |  | Today's meetings + open tasks as a standup summary. | [helpers/standup-report.md](helpers/standup-report.md) |
| `gws workflow +weekly-digest` |  | Weekly summary: this week's meetings + unread email count. | [helpers/weekly-digest.md](helpers/weekly-digest.md) |

## Inspect from the CLI

```bash
gws workflow --help                 # resources + helpers
gws workflow <resource> --help      # methods of a resource
```
