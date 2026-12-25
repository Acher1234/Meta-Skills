# `gws keep notes`

Google Keep API `v1` — resource `notes`. Back to [keep](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema keep.notes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a new note. |
| [`delete`](#delete) | ⚠️ | Deletes a note. Caller must have the `OWNER` role on the note to delete. |
| [`get`](#get) |  | Gets a note. |
| [`list`](#list) |  | Lists notes. Every list call returns a page of results with `page_size` as the upper bound of returned items. |

### `create`  ⚠️ write

Creates a new note.

```bash
gws keep notes create --json '{"title":"…"}'
```

- Output: `{"name":"…","title":"…","updateTime":"2026-01-01T09:00:00Z","attachments":[{"name":"…","mimeType":["…"]}],"permissions":[{"name":"…","role":"OWNER","email":"…"}]}`

### `delete`  ⚠️ write

Deletes a note. Caller must have the `OWNER` role on the note to delete. Deleting a note removes the resource immediately and cannot be undone. Any collaborators will lose access to the note.

```bash
gws keep notes delete --params '{"name": "notes/NOTE_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Name of the note to delete. |

### `get`

Gets a note.

```bash
gws keep notes get --params '{"name": "notes/NOTE_ID"}'
```

- Output: `{"name":"…","title":"…","updateTime":"2026-01-01T09:00:00Z","attachments":[{"name":"…","mimeType":["…"]}],"permissions":[{"name":"…","role":"OWNER","email":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Name of the resource. |

### `list`

Lists notes. Every list call returns a page of results with `page_size` as the upper bound of returned items. A `page_size` of zero allows the server to choose the upper bound. The ListNotesResponse contains at most `page_size` entries. If there are more things left to list, it provides a `next_page_token` value.

```bash
gws keep notes list
```

- Output: `{"notes":[{"name":"…","title":"…","updateTime":"2026-01-01T09:00:00Z"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `filter` | string |  | Filter for list results. If no filter is supplied, the `trashed` filter is applied by default. |
| `pageSize` | integer |  | The maximum number of results to return. |
| `pageToken` | string |  | The previous page's `next_page_token` field. |
