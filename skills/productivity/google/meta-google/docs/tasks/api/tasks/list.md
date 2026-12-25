# `gws tasks tasks list`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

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
| `completedMax` | query | string |  | Optional. Upper bound for a task's completion date (as a RFC 3339 timestamp) to filter by. The default is not to filter by completion date. |
| `completedMin` | query | string |  | Optional. Lower bound for a task's completion date (as a RFC 3339 timestamp) to filter by. The default is not to filter by completion date. |
| `dueMax` | query | string |  | Optional. Upper bound for a task's due date (as a RFC 3339 timestamp) to filter by. The default is not to filter by due date. |
| `dueMin` | query | string |  | Optional. Lower bound for a task's due date (as a RFC 3339 timestamp) to filter by. The default is not to filter by due date. |
| `maxResults` | query | integer |  | Optional. Maximum number of tasks returned on one page. The default is 20 (max allowed: 100). |
| `pageToken` | query | string |  | Optional. Token specifying the result page to return. |
| `showAssigned` | query | boolean |  | Optional. Flag indicating whether tasks assigned to the current user are returned in the result. The default is False. |
| `showCompleted` | query | boolean |  | Optional. Flag indicating whether completed tasks are returned in the result. Note that showHidden must also be True to show tasks completed in first party clients, such as the web UI and Google's mobile apps. The defau… |
| `showDeleted` | query | boolean |  | Optional. Flag indicating whether deleted tasks are returned in the result. The default is False. |
| `showHidden` | query | boolean |  | Optional. Flag indicating whether hidden tasks are returned in the result. The default is False. |
| `updatedMin` | query | string |  | Optional. Lower bound for a task's last modification time (as a RFC 3339 timestamp) to filter by. The default is not to filter by last modification time. |
