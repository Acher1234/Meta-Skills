# `gws tasks tasks`

Google Tasks API `v1` — resource `tasks`. Back to [tasks](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema tasks.tasks.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`clear`](#clear) | ⚠️ | Clears all completed tasks from the specified task list. |
| [`delete`](#delete) | ⚠️ | Deletes the specified task from the task list. |
| [`get`](#get) |  | Returns the specified task. |
| [`insert`](#insert) | ⚠️ | Creates a new task on the specified task list. |
| [`list`](#list) |  | Returns all tasks in the specified task list. |
| [`move`](#move) | ⚠️ | Moves the specified task to another position in the destination task list. |
| [`patch`](#patch) | ⚠️ | Updates the specified task. |
| [`update`](#update) | ⚠️ | Updates the specified task. |

### `clear`  ⚠️ write

Clears all completed tasks from the specified task list. The affected tasks will be marked as 'hidden' and no longer be returned by default when retrieving all tasks for a task list.

```bash
gws tasks tasks clear --params '{"tasklist": "@default"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |

### `delete`  ⚠️ write

Deletes the specified task from the task list. If the task is assigned, both the assigned task and the original task (in Docs, Chat Spaces) are deleted. To delete the assigned task only, navigate to the assignment surface and unassign the task from there.

```bash
gws tasks tasks delete --params '{"tasklist": "@default", "task": "TASK"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `task` | string | ✓ | Task identifier. |

### `get`

Returns the specified task.

```bash
gws tasks tasks get --params '{"tasklist": "@default", "task": "TASK"}'
```

- Output: `{"id":"…","title":"…","status":"…","due":"…","links":[{"description":"…","type":"…","link":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `task` | string | ✓ | Task identifier. |

### `insert`  ⚠️ write

Creates a new task on the specified task list. Tasks assigned from Docs or Chat Spaces cannot be inserted from Tasks Public API; they can only be created by assigning them from Docs or Chat Spaces. A user can have up to 20,000 non-hidden tasks per list and up to 100,000 tasks in total at a time.

```bash
gws tasks tasks insert --params '{"tasklist": "@default"}' --json '{"title":"…","status":"…","due":"…","hidden":true,"notes":"…"}'
```

- Output: `{"id":"…","title":"…","status":"…","due":"…","links":[{"description":"…","type":"…","link":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `parent` | string |  | Optional. Parent task identifier. |
| `previous` | string |  | Optional. Previous sibling task identifier. |

### `list`

Returns all tasks in the specified task list. Doesn't return assigned tasks by default (from Docs, Chat Spaces). A user can have up to 20,000 non-hidden tasks per list and up to 100,000 tasks in total at a time.

```bash
gws tasks tasks list --params '{"tasklist": "@default"}'
```

- Output: `{"items":[{"id":"…","title":"…","status":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `completedMax` | string |  | Optional. Upper bound for a task's completion date (as a RFC 3339 timestamp) to filter by. |
| `completedMin` | string |  | Optional. Lower bound for a task's completion date (as a RFC 3339 timestamp) to filter by. |
| `dueMax` | string |  | Optional. Upper bound for a task's due date (as a RFC 3339 timestamp) to filter by. |
| `dueMin` | string |  | Optional. Lower bound for a task's due date (as a RFC 3339 timestamp) to filter by. |
| `maxResults` | integer |  | Optional. Maximum number of tasks returned on one page. |
| `pageToken` | string |  | Optional. Token specifying the result page to return. |
| `showAssigned` | boolean |  | Optional. Flag indicating whether tasks assigned to the current user are returned in the result. |
| `showCompleted` | boolean |  | Optional. Flag indicating whether completed tasks are returned in the result. |
| `showDeleted` | boolean |  | Optional. Flag indicating whether deleted tasks are returned in the result. |
| `showHidden` | boolean |  | Optional. Flag indicating whether hidden tasks are returned in the result. |
| `updatedMin` | string |  | Optional. Lower bound for a task's last modification time (as a RFC 3339 timestamp) to filter by. |

### `move`  ⚠️ write

Moves the specified task to another position in the destination task list. If the destination list is not specified, the task is moved within its current list. This can include putting it as a child task under a new parent and/or move it to a different position among its sibling tasks. A user can have up to 2,000 subtasks per task.

```bash
gws tasks tasks move --params '{"tasklist": "@default", "task": "TASK"}'
```

- Output: `{"id":"…","title":"…","status":"…","due":"…","links":[{"description":"…","type":"…","link":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `task` | string | ✓ | Task identifier. |
| `destinationTasklist` | string |  | Optional. Destination task list identifier. |
| `parent` | string |  | Optional. New parent task identifier. |
| `previous` | string |  | Optional. New previous sibling task identifier. |

### `patch`  ⚠️ write

Updates the specified task. This method supports patch semantics.

```bash
gws tasks tasks patch --params '{"tasklist": "@default", "task": "TASK"}' --json '{"title":"…","status":"…","due":"…","hidden":true,"notes":"…"}'
```

- Output: `{"id":"…","title":"…","status":"…","due":"…","links":[{"description":"…","type":"…","link":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `task` | string | ✓ | Task identifier. |

### `update`  ⚠️ write

Updates the specified task.

```bash
gws tasks tasks update --params '{"tasklist": "@default", "task": "TASK"}' --json '{"title":"…","status":"…","due":"…","hidden":true,"notes":"…"}'
```

- Output: `{"id":"…","title":"…","status":"…","due":"…","links":[{"description":"…","type":"…","link":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `tasklist` | string | ✓ | Task list identifier. |
| `task` | string | ✓ | Task identifier. |
