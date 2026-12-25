# `gws keep notes permissions`

Google Keep API `v1` — resource `notes.permissions`. Back to [keep](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema keep.notes.permissions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchCreate`](#batchcreate) | ⚠️ | Creates one or more permissions on the note. |
| [`batchDelete`](#batchdelete) | ⚠️ | Deletes one or more permissions on the note. |

### `batchCreate`  ⚠️ write

Creates one or more permissions on the note. Only permissions with the `WRITER` role may be created. If adding any permission fails, then the entire request fails and no changes are made.

```bash
gws keep notes permissions batchCreate --params '{"parent": "notes/NOTE_ID"}' --json '{"requests":[{"parent":"…"}]}'
```

- Output: `{"permissions":[{"name":"…","role":"OWNER","email":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | The parent resource shared by all Permissions being created. |

### `batchDelete`  ⚠️ write

Deletes one or more permissions on the note. The specified entities will immediately lose access. A permission with the `OWNER` role can't be removed. If removing a permission fails, then the entire request fails and no changes are made. Returns a 400 bad request error if a specified permission does not exist on the note.

```bash
gws keep notes permissions batchDelete --params '{"parent": "notes/NOTE_ID"}' --json '{"names":["…"]}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | The parent resource shared by all permissions being deleted. |
