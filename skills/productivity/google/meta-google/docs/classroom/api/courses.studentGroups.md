# `gws classroom courses studentGroups`

Google Classroom API `v1` — resource `courses.studentGroups`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.studentGroups.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a student group for a course. |
| [`delete`](#delete) | ⚠️ | Deletes a student group. |
| [`list`](#list) |  | Returns a list of groups in a course. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields in a student group. |

### `create`  ⚠️ write

Creates a student group for a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create the student group or for access errors. * `NOT_FOUND` if the course does not exist or the requesting user doesn't have access to the course.

```bash
gws classroom courses studentGroups create --params '{"courseId": "COURSE_ID"}' --json '{"title":"…"}'
```

- Output: `{"id":"…","title":"…","courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course. |

### `delete`  ⚠️ write

Deletes a student group. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested student group or for access errors. * `NOT_FOUND` if the student group does not exist or the user does not have access to the student group.

```bash
gws classroom courses studentGroups delete --params '{"courseId": "COURSE_ID", "id": "STUDENT_GROUP_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course containing the student group to delete. |
| `id` | string | ✓ | Required. The identifier of the student group to delete. |

### `list`

Returns a list of groups in a course. This method returns the following error codes: * `NOT_FOUND` if the course does not exist.

```bash
gws classroom courses studentGroups list --params '{"courseId": "COURSE_ID"}'
```

- Output: `{"studentGroups":[{"id":"…","title":"…","courseId":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates one or more fields in a student group. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to modify the requested student group or for access errors. * `NOT_FOUND` if the student group does not exist or the user does not have access to the student group.

```bash
gws classroom courses studentGroups patch --params '{"courseId": "COURSE_ID", "id": "STUDENT_GROUP_ID"}' --json '{"title":"…"}'
```

- Output: `{"id":"…","title":"…","courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `id` | string | ✓ | Required. Identifier of the student group. |
| `updateMask` | string |  | Required. Mask that identifies which fields on the student group to update. |
