# `gws keep notes permissions`

Google Keep API `v1` — resource `notes.permissions`. Back to [keep](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema keep.notes.permissions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchCreate`](#batchcreate) | ⚠️ | Creates one or more permissions on the note. |
| [`batchDelete`](#batchdelete) | ⚠️ | Deletes one or more permissions on the note. |

### `batchCreate`  ⚠️ write

Creates one or more permissions on the note.

```bash
gws keep notes permissions batchCreate --params '{"parent": "notes/NOTE_ID"}' --json '{…}'
```

- HTTP: `POST v1/notes/{notesId}/permissions:batchCreate`
- Body `--json`: `BatchCreatePermissionsRequest` — `requests`
- Returns: `BatchCreatePermissionsResponse`
- Scopes: `keep`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | The parent resource shared by all Permissions being created. |

### `batchDelete`  ⚠️ write

Deletes one or more permissions on the note.

```bash
gws keep notes permissions batchDelete --params '{"parent": "notes/NOTE_ID"}' --json '{…}'
```

- HTTP: `POST v1/notes/{notesId}/permissions:batchDelete`
- Body `--json`: `BatchDeletePermissionsRequest` — `names`
- Returns: `Empty`
- Scopes: `keep`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | The parent resource shared by all permissions being deleted. |
