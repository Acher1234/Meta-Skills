# `gws tasks tasks insert`

Google Tasks API `v1`. Resource index: [tasks](../tasks.md) · syntax and flags: [shared](../../../shared.md).

### `insert`  ⚠️ write

Creates a new task on the specified task list. Tasks assigned from Docs or Chat Spaces cannot be inserted from Tasks Public API; they can only be created by assigning them from Docs or Chat Spaces. A user can have up to 20,000 non-hidden tasks per list and up to 100,000 tasks in total at a time.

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
