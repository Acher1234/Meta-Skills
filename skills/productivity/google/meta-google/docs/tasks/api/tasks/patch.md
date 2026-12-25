# `gws tasks tasks patch`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates the specified task.

```bash
gws tasks tasks patch --params '{"tasklist": "@default", "task": "TASK"}' --json '{…}'
```

- HTTP: `PATCH tasks/v1/lists/{tasklist}/tasks/{task}`
- Body `--json`: `Task` — `position`, `deleted`, `status`, `hidden`, `etag`, `completed`, `title`, `parent`, …
- Returns: `Task`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |
