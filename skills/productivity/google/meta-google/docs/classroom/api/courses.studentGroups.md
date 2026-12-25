# `gws classroom courses studentGroups`

Google Classroom API `v1` — resource `courses.studentGroups`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.studentGroups.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a student group for a course. |
| [`delete`](#delete) | ⚠️ | Deletes a student group. |
| [`list`](#list) |  | Returns a list of groups in a course. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields in a student group. |

### `create`  ⚠️ write

Creates a student group for a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create the student group or for access errors. * `NOT_FOUND` if the course does not exist or the requesting user doesn't have access to the course.

```bash
gws classroom courses studentGroups create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/studentGroups`
- Body `--json`: `StudentGroup` — `title`, `courseId`, `id`
- Returns: `StudentGroup`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |

### `delete`  ⚠️ write

Deletes a student group. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested student group or for access errors. * `NOT_FOUND` if the student group does not exist or the user does not have access to the student group.

```bash
gws classroom courses studentGroups delete --params '{"courseId": "COURSE_ID", "id": "STUDENT_GROUP_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/studentGroups/{id}`
- Returns: `Empty`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course containing the student group to delete. |
| `id` | path | string | ✓ | Required. The identifier of the student group to delete. |

### `list`

Returns a list of groups in a course. This method returns the following error codes: * `NOT_FOUND` if the course does not exist.

```bash
gws classroom courses studentGroups list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/studentGroups`
- Returns: `ListStudentGroupsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates one or more fields in a student group. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to modify the requested student group or for access errors. * `NOT_FOUND` if the student group does not exist or the user does not have access to the student group.

```bash
gws classroom courses studentGroups patch --params '{"courseId": "COURSE_ID", "id": "STUDENT_GROUP_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/studentGroups/{id}`
- Body `--json`: `StudentGroup` — `title`, `courseId`, `id`
- Returns: `StudentGroup`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `id` | path | string | ✓ | Required. Identifier of the student group. |
| `updateMask` | query | string |  | Required. Mask that identifies which fields on the student group to update. |
