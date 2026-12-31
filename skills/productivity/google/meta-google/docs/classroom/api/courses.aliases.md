# `gws classroom courses aliases`

Google Classroom API `v1` — resource `courses.aliases`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.aliases.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates an alias for a course. |
| [`delete`](#delete) | ⚠️ | Deletes an alias of a course. |
| [`list`](#list) |  | Returns a list of aliases for a course. |

### `create`  ⚠️ write

Creates an alias for a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create the alias or for access errors. * `NOT_FOUND` if the course does not exist. * `ALREADY_EXISTS` if the alias already exists.

```bash
gws classroom courses aliases create --params '{"courseId": "COURSE_ID"}' --json '{"alias":"…"}'
```

- Output: `{"alias":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course to alias. |

### `delete`  ⚠️ write

Deletes an alias of a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to remove the alias or for access errors. * `NOT_FOUND` if the alias does not exist.

```bash
gws classroom courses aliases delete --params '{"courseId": "COURSE_ID", "alias": "ALIAS"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course whose alias should be deleted. |
| `alias` | string | ✓ | Alias to delete. This may not be the Classroom-assigned identifier. |

### `list`

Returns a list of aliases for a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the course or for access errors. * `NOT_FOUND` if the course does not exist.

```bash
gws classroom courses aliases list --params '{"courseId": "COURSE_ID"}'
```

- Output: `{"nextPageToken":"…","aliases":[{"alias":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | The identifier of the course. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
