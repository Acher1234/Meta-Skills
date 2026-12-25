# `gws keep notes`

Google Keep API `v1` — resource `notes`. Back to [keep](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema keep.notes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a new note. |
| [`delete`](#delete) | ⚠️ | Deletes a note. Caller must have the `OWNER` role on the note to delete. Deleting a note removes the resource immediate… |
| [`get`](#get) |  | Gets a note. |
| [`list`](#list) |  | Lists notes. Every list call returns a page of results with `page_size` as the upper bound of returned items. A `page_s… |

### `create`  ⚠️ write

Creates a new note.

```bash
gws keep notes create --json '{…}'
```

- HTTP: `POST v1/notes`
- Body `--json`: `Note` — `permissions`, `body`, `name`, `trashTime`, `updateTime`, `title`, `createTime`, `trashed`, …
- Returns: `Note`
- Scopes: `keep`

### `delete`  ⚠️ write

Deletes a note. Caller must have the `OWNER` role on the note to delete. Deleting a note removes the resource immediately and cannot be undone. Any collaborators will lose access to the note.

```bash
gws keep notes delete --params '{"name": "notes/NOTE_ID"}'
```

- HTTP: `DELETE v1/notes/{notesId}`
- Returns: `Empty`
- Scopes: `keep`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Name of the note to delete. |

### `get`

Gets a note.

```bash
gws keep notes get --params '{"name": "notes/NOTE_ID"}'
```

- HTTP: `GET v1/notes/{notesId}`
- Returns: `Note`
- Scopes: `keep`, `keep.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Name of the resource. |

### `list`

Lists notes. Every list call returns a page of results with `page_size` as the upper bound of returned items. A `page_size` of zero allows the server to choose the upper bound. The ListNotesResponse contains at most `page_size` entries. If there are more things left to list, it provides a `next_page_token` value. (Page tokens are opaque values.) To get the next page of results, copy the result's…

```bash
gws keep notes list
```

- HTTP: `GET v1/notes`
- Returns: `ListNotesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `keep`, `keep.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `filter` | query | string |  | Filter for list results. If no filter is supplied, the `trashed` filter is applied by default. Valid fields to filter by are: `create_time`, `update_time`, `trash_time`, and `trashed`. Filter syntax follows the Google A… |
| `pageSize` | query | integer |  | The maximum number of results to return. |
| `pageToken` | query | string |  | The previous page's `next_page_token` field. |
