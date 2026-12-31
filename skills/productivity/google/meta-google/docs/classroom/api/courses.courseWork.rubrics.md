# `gws classroom courses courseWork rubrics`

Google Classroom API `v1` — resource `courses.courseWork.rubrics`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.courseWork.rubrics.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a rubric. The requesting user and course owner must have rubrics creation capabilities. |
| [`delete`](#delete) | ⚠️ | Deletes a rubric. The requesting user and course owner must have rubrics creation capabilities. |
| [`get`](#get) |  | Returns a rubric. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. |
| [`list`](#list) |  | Returns a list of rubrics that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. |

### `create`  ⚠️ write

Creates a rubric. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. For further details, see Rubrics structure and known limitations. This request must be made by the Google Cloud console of the OAuth client ID used to create the parent course work item.

```bash
gws classroom courses courseWork rubrics create --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}' --json '{"criteria":[{"title":"…","description":"…"}]}'
```

- Output: `{"id":"…","courseId":"…","updateTime":"2026-01-01T09:00:00Z","courseWorkId":"…","sourceSpreadsheetId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | string | ✓ | Required. Identifier of the course work. |

### `delete`  ⚠️ write

Deletes a rubric. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. This request must be made by the Google Cloud console of the OAuth client ID used to create the corresponding rubric.

```bash
gws classroom courses courseWork rubrics delete --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | string | ✓ | Required. Identifier of the course work. |
| `id` | string | ✓ | Required. Identifier of the rubric. |

### `get`

Returns a rubric. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course, course work, or rubric doesn't exist or if the user doesn't have access to the corresponding course work.

```bash
gws classroom courses courseWork rubrics get --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}'
```

- Output: `{"id":"…","courseId":"…","updateTime":"2026-01-01T09:00:00Z","courseWorkId":"…","sourceSpreadsheetId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | string | ✓ | Required. Identifier of the course work. |
| `id` | string | ✓ | Required. Identifier of the rubric. |

### `list`

Returns a list of rubrics that the requester is permitted to view. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or course work doesn't exist or if the user doesn't have access to the corresponding course work.

```bash
gws classroom courses courseWork rubrics list --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}'
```

- Output: `{"rubrics":[{"id":"…","courseId":"…","updateTime":"2026-01-01T09:00:00Z"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | string | ✓ | Required. Identifier of the course work. |
| `pageSize` | integer |  | The maximum number of rubrics to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. Rubric update capabilities are limited once grading has started. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. This request must be made by the Google Cloud console of the OAuth client ID used to create the parent course work item.

```bash
gws classroom courses courseWork rubrics patch --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "RUBRIC_ID"}' --json '{"criteria":[{"title":"…","description":"…"}]}'
```

- Output: `{"id":"…","courseId":"…","updateTime":"2026-01-01T09:00:00Z","courseWorkId":"…","sourceSpreadsheetId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | string | ✓ | Required. Identifier of the course work. |
| `id` | string | ✓ | Optional. Identifier of the rubric. |
| `updateMask` | string |  | Optional. Mask that identifies which fields on the rubric to update. |
