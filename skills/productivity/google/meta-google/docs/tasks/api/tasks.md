# `gws tasks tasks`

Google Tasks API `v1` — resource `tasks`. Back to [tasks](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema tasks.tasks.<method>`.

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

Clears all completed tasks from the specified task list.

```bash
gws tasks tasks clear --params '{"tasklist": "@default"}'
```

- HTTP: `POST tasks/v1/lists/{tasklist}/clear`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |

### `delete`  ⚠️ write

Deletes the specified task from the task list.

```bash
gws tasks tasks delete --params '{"tasklist": "@default", "task": "TASK"}'
```

- HTTP: `DELETE tasks/v1/lists/{tasklist}/tasks/{task}`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |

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

### `insert`  ⚠️ write

Creates a new task on the specified task list.

```bash
gws tasks tasks insert --params '{"tasklist": "@default"}' --json '{…}'
```

- HTTP: `POST tasks/v1/lists/{tasklist}/tasks`
- Body `--json`: `Task` — `kind`, `status`, `due`, `links`, `deadline`, `position`, `id`, `etag`, …
- Returns: `Task`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `parent` | query | string |  | Optional. Parent task identifier. |
| `previous` | query | string |  | Optional. Previous sibling task identifier. |

### `list`

Returns all tasks in the specified task list.

```bash
gws tasks tasks list --params '{"tasklist": "@default"}'
```

- HTTP: `GET tasks/v1/lists/{tasklist}/tasks`
- Returns: `Tasks`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `tasks`, `tasks.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `completedMax` | query | string |  | Optional. Upper bound for a task's completion date (as a RFC 3339 timestamp) to filter by. |
| `completedMin` | query | string |  | Optional. Lower bound for a task's completion date (as a RFC 3339 timestamp) to filter by. |
| `dueMax` | query | string |  | Optional. Upper bound for a task's due date (as a RFC 3339 timestamp) to filter by. |
| `dueMin` | query | string |  | Optional. Lower bound for a task's due date (as a RFC 3339 timestamp) to filter by. |
| `maxResults` | query | integer |  | Optional. Maximum number of tasks returned on one page. |
| `pageToken` | query | string |  | Optional. Token specifying the result page to return. |
| `showAssigned` | query | boolean |  | Optional. Flag indicating whether tasks assigned to the current user are returned in the result. |
| `showCompleted` | query | boolean |  | Optional. Flag indicating whether completed tasks are returned in the result. |
| `showDeleted` | query | boolean |  | Optional. Flag indicating whether deleted tasks are returned in the result. |
| `showHidden` | query | boolean |  | Optional. Flag indicating whether hidden tasks are returned in the result. |
| `updatedMin` | query | string |  | Optional. Lower bound for a task's last modification time (as a RFC 3339 timestamp) to filter by. |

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
| `destinationTasklist` | query | string |  | Optional. Destination task list identifier. |
| `parent` | query | string |  | Optional. New parent task identifier. |
| `previous` | query | string |  | Optional. New previous sibling task identifier. |

### `patch`  ⚠️ write

Updates the specified task.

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

### `update`  ⚠️ write

Updates the specified task.

```bash
gws tasks tasks update --params '{"tasklist": "@default", "task": "TASK"}' --json '{…}'
```

- HTTP: `PUT tasks/v1/lists/{tasklist}/tasks/{task}`
- Body `--json`: `Task` — `kind`, `status`, `due`, `links`, `deadline`, `position`, `id`, `etag`, …
- Returns: `Task`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
| `task` | path | string | ✓ | Task identifier. |
