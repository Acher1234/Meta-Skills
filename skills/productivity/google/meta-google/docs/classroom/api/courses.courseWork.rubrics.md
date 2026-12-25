# `gws classroom courses courseWork rubrics`

Google Classroom API `v1` — resource `courses.courseWork.rubrics`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.courseWork.rubrics.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a rubric. The requesting user and course owner must have rubrics creation capabilities. |
| [`delete`](#delete) | ⚠️ | Deletes a rubric. The requesting user and course owner must have rubrics creation capabilities. |
| [`get`](#get) |  | Returns a rubric. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. |
| [`list`](#list) |  | Returns a list of rubrics that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. |

### `create`  ⚠️ write

Creates a rubric. The requesting user and course owner must have rubrics creation capabilities.

```bash
gws classroom courses courseWork rubrics create --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics`
- Body `--json`: `Rubric` — `courseId`, `updateTime`, `id`, `courseWorkId`, `sourceSpreadsheetId`, `creationTime`, `criteria`
- Returns: `Rubric`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |

### `delete`  ⚠️ write

Deletes a rubric. The requesting user and course owner must have rubrics creation capabilities.

```bash
gws classroom courses courseWork rubrics delete --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics/{id}`
- Returns: `Empty`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |
| `id` | path | string | ✓ | Required. Identifier of the rubric. |

### `get`

Returns a rubric. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses courseWork rubrics get --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics/{id}`
- Returns: `Rubric`
- Scopes: `classroom.coursework.me`, `classroom.coursework.me.readonly`, `classroom.coursework.students`, `classroom.coursework.students.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |
| `id` | path | string | ✓ | Required. Identifier of the rubric. |

### `list`

Returns a list of rubrics that the requester is permitted to view.

```bash
gws classroom courses courseWork rubrics list --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics`
- Returns: `ListRubricsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.coursework.me`, `classroom.coursework.me.readonly`, `classroom.coursework.students`, `classroom.coursework.students.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |
| `pageSize` | query | integer |  | The maximum number of rubrics to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated.

```bash
gws classroom courses courseWork rubrics patch --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics/{id}`
- Body `--json`: `Rubric` — `courseId`, `updateTime`, `id`, `courseWorkId`, `sourceSpreadsheetId`, `creationTime`, `criteria`
- Returns: `Rubric`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |
| `id` | path | string | ✓ | Optional. Identifier of the rubric. |
| `updateMask` | query | string |  | Optional. Mask that identifies which fields on the rubric to update. |
