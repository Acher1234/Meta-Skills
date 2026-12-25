# `gws tasks tasks get`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns the specified task.

```bash
gws tasks tasks get --params '{"tasklist": "@default", "task": "TASK"}'
```

- HTTP: `GET tasks/v1/lists/{tasklist}/tasks/{task}`
- Returns: `Task`
- Scopes: `tasks`, `tasks.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |
