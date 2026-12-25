# `gws tasks tasklists`

Google Tasks API `v1` — resource `tasklists`. Back to [tasks](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema tasks.tasklists.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Deletes the authenticated user's specified task list. |
| [`get`](#get) |  | Returns the authenticated user's specified task list. |
| [`insert`](#insert) | ⚠️ | Creates a new task list and adds it to the authenticated user's task lists. |
| [`list`](#list) |  | Returns all the authenticated user's task lists. |
| [`patch`](#patch) | ⚠️ | Updates the authenticated user's specified task list. |
| [`update`](#update) | ⚠️ | Updates the authenticated user's specified task list. |

### `delete`  ⚠️ write

Deletes the authenticated user's specified task list. If the list contains assigned tasks, both the assigned tasks and the original tasks in the assignment surface (Docs, Chat Spaces) are deleted. The user's default task list cannot be deleted.

```bash
gws tasks tasklists delete --params '{"tasklist": "@default"}'
```

- HTTP: `DELETE tasks/v1/users/@me/lists/{tasklist}`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. The default task list cannot be deleted. |

### `get`

Returns the authenticated user's specified task list.

```bash
gws tasks tasklists get --params '{"tasklist": "@default"}'
```

- HTTP: `GET tasks/v1/users/@me/lists/{tasklist}`
- Returns: `TaskList`
- Scopes: `tasks`, `tasks.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. Use "@default" to get the authenticated user's default task list. |

### `insert`  ⚠️ write

Creates a new task list and adds it to the authenticated user's task lists. A user can have up to 2000 lists at a time.

```bash
gws tasks tasklists insert --json '{…}'
```

- HTTP: `POST tasks/v1/users/@me/lists`
- Body `--json`: `TaskList` — `updated`, `kind`, `title`, `etag`, `selfLink`, `id`
- Returns: `TaskList`
- Scopes: `tasks`

### `list`

Returns all the authenticated user's task lists. A user can have up to 2000 lists at a time.

```bash
gws tasks tasklists list
```

- HTTP: `GET tasks/v1/users/@me/lists`
- Returns: `TaskLists`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `tasks`, `tasks.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `maxResults` | query | integer |  | Optional. Maximum number of task lists returned on one page. |
| `pageToken` | query | string |  | Optional. Token specifying the result page to return. |

### `patch`  ⚠️ write

Updates the authenticated user's specified task list. This method supports patch semantics.

```bash
gws tasks tasklists patch --params '{"tasklist": "@default"}' --json '{…}'
```

- HTTP: `PATCH tasks/v1/users/@me/lists/{tasklist}`
- Body `--json`: `TaskList` — `updated`, `kind`, `title`, `etag`, `selfLink`, `id`
- Returns: `TaskList`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |

### `update`  ⚠️ write

Updates the authenticated user's specified task list.

```bash
gws tasks tasklists update --params '{"tasklist": "@default"}' --json '{…}'
```

- HTTP: `PUT tasks/v1/users/@me/lists/{tasklist}`
- Body `--json`: `TaskList` — `updated`, `kind`, `title`, `etag`, `selfLink`, `id`
- Returns: `TaskList`
- Scopes: `tasks`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `tasklist` | path | string | ✓ | Task list identifier. |
