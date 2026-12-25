# `gws tasks tasks patch`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates the specified task. This method supports patch semantics.

```bash
gws tasks tasks patch --params '{"tasklist": "@default", "task": "TASK"}' --json '{…}'
```

- HTTP: `PATCH tasks/v1/lists/{tasklist}/tasks/{task}`
- Body `--json`: `Task` — `kind`, `status`, `due`, `links`, `deadline`, `position`, `id`, `etag`, …
- Returns: `Task`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |
