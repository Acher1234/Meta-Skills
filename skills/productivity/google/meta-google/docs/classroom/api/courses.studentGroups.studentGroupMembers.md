# `gws classroom courses studentGroups studentGroupMembers`

Google Classroom API `v1` — resource `courses.studentGroups.studentGroupMembers`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.studentGroups.studentGroupMembers.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a student group member for a student group. |
| [`delete`](#delete) | ⚠️ | Deletes a student group member. |
| [`list`](#list) |  | Returns a list of students in a group. |

### `create`  ⚠️ write

Creates a student group member for a student group. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create the student group or member for access errors. * `NOT_FOUND` if the student group does not exist or the user does not have access to the student group. * `ALREADY_EXISTS` if the student group member already exists.

```bash
gws classroom courses studentGroups studentGroupMembers create --params '{"courseId": "COURSE_ID", "studentGroupId": "STUDENT_GROUP_ID"}' --json '{}'
```

- Output: `{"userId":"…","courseId":"…","studentGroupId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course. |
| `studentGroupId` | string | ✓ | Required. The identifier of the student group. |

### `delete`  ⚠️ write

Deletes a student group member. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested student group member or for access errors. * `NOT_FOUND` if the student group member does not exist or the user does not have access to the student group.

```bash
gws classroom courses studentGroups studentGroupMembers delete --params '{"courseId": "COURSE_ID", "studentGroupId": "STUDENT_GROUP_ID", "userId": "USER_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course containing the relevant student group. |
| `studentGroupId` | string | ✓ | Required. The identifier of the student group containing the student group member to delete. |
| `userId` | string | ✓ | Required. The identifier of the student group member to delete. |

### `list`

Returns a list of students in a group. This method returns the following error codes: * `NOT_FOUND` if the course or student group does not exist.

```bash
gws classroom courses studentGroups studentGroupMembers list --params '{"courseId": "COURSE_ID", "studentGroupId": "STUDENT_GROUP_ID"}'
```

- Output: `{"studentGroupMembers":[{"userId":"…","courseId":"…","studentGroupId":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course. |
| `studentGroupId` | string | ✓ | Required. The identifier of the student group. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
