# `gws classroom courses teachers`

Google Classroom API `v1` — resource `courses.teachers`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.teachers.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a teacher of a course. |
| [`delete`](#delete) | ⚠️ | Removes the specified teacher from the specified course. |
| [`get`](#get) |  | Returns a teacher of a course. |
| [`list`](#list) |  | Returns a list of teachers of this course that the requester is permitted to view. |

### `create`  ⚠️ write

Creates a teacher of a course.

```bash
gws classroom courses teachers create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/teachers`
- Body `--json`: `Teacher` — `profile`, `courseId`, `userId`
- Returns: `Teacher`
- Scopes: `classroom.profile.emails`, `classroom.profile.photos`, `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |

### `delete`  ⚠️ write

Removes the specified teacher from the specified course.

```bash
gws classroom courses teachers delete --params '{"courseId": "COURSE_ID", "userId": "USER_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/teachers/{userId}`
- Returns: `Empty`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `userId` | path | string | ✓ | Identifier of the teacher to delete. |

### `get`

Returns a teacher of a course.

```bash
gws classroom courses teachers get --params '{"courseId": "COURSE_ID", "userId": "USER_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/teachers/{userId}`
- Returns: `Teacher`
- Scopes: `classroom.profile.emails`, `classroom.profile.photos`, `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `userId` | path | string | ✓ | Identifier of the teacher to return. |

### `list`

Returns a list of teachers of this course that the requester is permitted to view.

```bash
gws classroom courses teachers list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/teachers`
- Returns: `ListTeachersResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.profile.emails`, `classroom.profile.photos`, `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
