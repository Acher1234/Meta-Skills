# `gws tasks tasks delete`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes the specified task from the task list. If the task is assigned, both the assigned task and the original task (in Docs, Chat Spaces) are deleted. To delete the assigned task only, navigate to the assignment surface and unassign the task from there.

```bash
gws tasks tasks delete --params '{"tasklist": "@default", "task": "TASK"}'
```

- HTTP: `DELETE tasks/v1/lists/{tasklist}/tasks/{task}`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |
