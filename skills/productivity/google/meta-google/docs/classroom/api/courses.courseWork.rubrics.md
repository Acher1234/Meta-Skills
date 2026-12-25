# `gws classroom courses courseWork rubrics`

Google Classroom API `v1` — resource `courses.courseWork.rubrics`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.courseWork.rubrics.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a rubric. The requesting user and course owner must have rubrics creation capabilities. For details, see licens… |
| [`delete`](#delete) | ⚠️ | Deletes a rubric. The requesting user and course owner must have rubrics creation capabilities. For details, see licens… |
| [`get`](#get) |  | Returns a rubric. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_AR… |
| [`list`](#list) |  | Returns a list of rubrics that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. Rubric update capabilities… |

### `create`  ⚠️ write

Creates a rubric. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. For further details, see Rubrics structure and known limitations. This request must be made by the Google Cloud console of the OAuth client ID used to create the parent course work item. This method returns the following error codes: * `PERMISSION_DENIED` if the…

```bash
gws classroom courses courseWork rubrics create --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics`
- Body `--json`: `Rubric` — `courseId`, `criteria`, `courseWorkId`, `updateTime`, `id`, `sourceSpreadsheetId`, `creationTime`
- Returns: `Rubric`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |

### `delete`  ⚠️ write

Deletes a rubric. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. This request must be made by the Google Cloud console of the OAuth client ID used to create the corresponding rubric. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project didn't create the corresponding rubric,…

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

Returns a rubric. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course, course work, or rubric doesn't exist or if the user doesn't have access to the corresponding course work.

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

Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. Rubric update capabilities are limited once grading has started. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. This request must be made by the Google Cloud console of the OAuth client ID used to create the parent course work item. T…

```bash
gws classroom courses courseWork rubrics patch --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWork/{courseWorkId}/rubrics/{id}`
- Body `--json`: `Rubric` — `courseId`, `criteria`, `courseWorkId`, `updateTime`, `id`, `sourceSpreadsheetId`, `creationTime`
- Returns: `Rubric`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |
| `id` | path | string | ✓ | Optional. Identifier of the rubric. |
| `updateMask` | query | string |  | Optional. Mask that identifies which fields on the rubric to update. This field is required to do an update. The update fails if invalid fields are specified. There are multiple options to define the criteria of a rubri… |
