# `gws classroom courses students`

Google Classroom API `v1` — resource `courses.students`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.students.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Adds a user as a student of a course. |
| [`delete`](#delete) | ⚠️ | Deletes a student of a course. |
| [`get`](#get) |  | Returns a student of a course. |
| [`list`](#list) |  | Returns a list of students of this course that the requester is permitted to view. |

### `create`  ⚠️ write

Adds a user as a student of a course.

```bash
gws classroom courses students create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/students`
- Body `--json`: `Student` — `courseId`, `studentWorkFolder`, `userId`, `profile`
- Returns: `Student`
- Scopes: `classroom.profile.emails`, `classroom.profile.photos`, `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course to create the student in. |
| `enrollmentCode` | query | string |  | Enrollment code of the course to create the student in. |

### `delete`  ⚠️ write

Deletes a student of a course.

```bash
gws classroom courses students delete --params '{"courseId": "COURSE_ID", "userId": "USER_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/students/{userId}`
- Returns: `Empty`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `userId` | path | string | ✓ | Identifier of the student to delete. |

### `get`

Returns a student of a course.

```bash
gws classroom courses students get --params '{"courseId": "COURSE_ID", "userId": "USER_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/students/{userId}`
- Returns: `Student`
- Scopes: `classroom.profile.emails`, `classroom.profile.photos`, `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `userId` | path | string | ✓ | Identifier of the student to return. |

### `list`

Returns a list of students of this course that the requester is permitted to view.

```bash
gws classroom courses students list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/students`
- Returns: `ListStudentsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.profile.emails`, `classroom.profile.photos`, `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
