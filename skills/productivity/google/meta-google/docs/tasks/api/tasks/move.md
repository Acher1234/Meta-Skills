# `gws tasks tasks move`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `move`  ⚠️ write

Moves the specified task to another position in the destination task list.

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
| `destinationTasklist` | query | string |  | Optional. Destination task list identifier. If set, the task is moved from tasklist to the destinationTasklist list. Otherwise the task is moved within its current list. |
| `parent` | query | string |  | Optional. New parent task identifier. If the task is moved to the top level, this parameter is omitted. The task set as parent must exist in the task list and can not be hidden. Exceptions: 1. Assigned and repeating tas… |
| `previous` | query | string |  | Optional. New previous sibling task identifier. If the task is moved to the first position among its siblings, this parameter is omitted. The task set as previous must exist in the task list and can not be hidden. Excep… |
