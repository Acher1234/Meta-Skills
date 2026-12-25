# Google Tasks — `gws tasks`

API `tasks` `v1` · 14 methods in 2 resources · 0 helpers · Discovery revision `20261208`

Task lists and tasks (title, notes, due date, completion, subtasks). Default list id: `@default`.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

List task lists:

```bash
gws tasks tasklists list
```

List open tasks:

```bash
gws tasks tasks list --params '{"tasklist": "@default", "showCompleted": false}'
```

Add a task:

```bash
gws tasks tasks insert --params '{"tasklist": "@default"}' --json '{"title": "Send report", "due": "2026-12-20T00:00:00Z"}'
```

Complete a task:

```bash
gws tasks tasks patch --params '{"tasklist": "@default", "task": "TASK_ID"}' --json '{"status": "completed"}'
```

## Good to know

- `due` keeps only the date part; the time is ignored by Google Tasks.

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws tasks tasklists` | `delete`, `get`, `insert`, `list`, `patch`, `update` | [api/tasklists.md](api/tasklists.md) |
| `gws tasks tasks` | `clear`, `delete`, `get`, `insert`, `list`, `move`, `patch`, `update` | [api/tasks.md](api/tasks.md) |

## Inspect from the CLI

```bash
gws tasks --help                 # resources + helpers
gws tasks <resource> --help      # methods of a resource
gws schema tasks.tasklists.delete   # params + body schema of one method
```
