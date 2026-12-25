# `gws classroom courses students`

Google Classroom API `v1` — resource `courses.students`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.students.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Adds a user as a student of a course. |
| [`delete`](#delete) | ⚠️ | Deletes a student of a course. |
| [`get`](#get) |  | Returns a student of a course. |
| [`list`](#list) |  | Returns a list of students of this course that the requester is permitted to view. |

### `create`  ⚠️ write

Adds a user as a student of a course. Domain administrators are permitted to directly add users within their domain as students to courses within their domain. Students are permitted to add themselves to a course using an enrollment code.

```bash
gws classroom courses students create --params '{"courseId": "COURSE_ID"}' --json '{"studentWorkFolder":{"title":"…","alternateLink":"…"},"profile":{"emailAddress":"…","verifiedTeacher":true,"photoUrl":"…"}}'
```

- Output: `{"userId":"…","studentWorkFolder":{"id":"…","title":"…","alternateLink":"…"},"profile":{"id":"…","emailAddress":"…","verifiedTeacher":true},"courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course to create the student in. |
| `enrollmentCode` | string |  | Enrollment code of the course to create the student in. |

### `delete`  ⚠️ write

Deletes a student of a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete students of this course or for access errors. * `NOT_FOUND` if no student of this course has the requested ID or if the course does not exist.

```bash
gws classroom courses students delete --params '{"courseId": "COURSE_ID", "userId": "USER_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `userId` | string | ✓ | Identifier of the student to delete. |

### `get`

Returns a student of a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to view students of this course or for access errors. * `NOT_FOUND` if no student of this course has the requested ID or if the course does not exist.

```bash
gws classroom courses students get --params '{"courseId": "COURSE_ID", "userId": "USER_ID"}'
```

- Output: `{"userId":"…","studentWorkFolder":{"id":"…","title":"…","alternateLink":"…"},"profile":{"id":"…","emailAddress":"…","verifiedTeacher":true},"courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `userId` | string | ✓ | Identifier of the student to return. |

### `list`

Returns a list of students of this course that the requester is permitted to view. This method returns the following error codes: * `NOT_FOUND` if the course does not exist. * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses students list --params '{"courseId": "COURSE_ID"}'
```

- Output: `{"nextPageToken":"…","students":[{"userId":"…","courseId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
