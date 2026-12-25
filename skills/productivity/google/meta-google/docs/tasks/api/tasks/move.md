# `gws tasks tasks move`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `move`  ⚠️ write

Moves the specified task to another position in the destination task list. If the destination list is not specified, the task is moved within its current list. This can include putting it as a child task under a new parent and/or move it to a different position among its sibling tasks. A user can have up to 2,000 subtasks per task.

```bash
gws tasks tasks move --params '{"tasklist": "@default", "task": "TASK"}'
```

- HTTP: `POST tasks/v1/lists/{tasklist}/tasks/{task}/move`
- Returns: `Task`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |
| `destinationTasklist` | query | string |  | Optional. Destination task list identifier. |
| `parent` | query | string |  | Optional. New parent task identifier. |
| `previous` | query | string |  | Optional. New previous sibling task identifier. |
