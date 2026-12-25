# `gws tasks tasks clear`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `clear`  ⚠️ write

Clears all completed tasks from the specified task list.

```bash
gws tasks tasks clear --params '{"tasklist": "@default"}'
```

- HTTP: `POST tasks/v1/lists/{tasklist}/clear`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
