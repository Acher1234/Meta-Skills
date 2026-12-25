# `gws tasks tasks list`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Returns all tasks in the specified task list. Doesn't return assigned tasks by default (from Docs, Chat Spaces). A user can have up to 20,000 non-hidden tasks per list and up to 100,000 tasks in total at a time.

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
