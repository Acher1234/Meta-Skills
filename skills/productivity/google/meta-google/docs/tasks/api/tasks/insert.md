# `gws tasks tasks insert`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `insert`  ⚠️ write

Creates a new task on the specified task list.

```bash
gws tasks tasks insert --params '{"tasklist": "@default"}' --json '{…}'
```

- HTTP: `POST tasks/v1/lists/{tasklist}/tasks`
- Body `--json`: `Task` — `position`, `deleted`, `status`, `hidden`, `etag`, `completed`, `title`, `parent`, …
- Returns: `Task`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `parent` | query | string |  | Optional. Parent task identifier. If the task is created at the top level, this parameter is omitted. An assigned task cannot be a parent task, nor can it have a parent. Setting the parent to an assigned task results in… |
| `previous` | query | string |  | Optional. Previous sibling task identifier. If the task is created at the first position among its siblings, this parameter is omitted. |
