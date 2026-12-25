# `gws classroom courses`

Google Classroom API `v1` — resource `courses`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a course. The user specified in `ownerId` is the owner of the created course and added as a teacher. |
| [`delete`](#delete) | ⚠️ | Deletes a course. |
| [`get`](#get) |  | Returns a course. |
| [`getGradingPeriodSettings`](#getgradingperiodsettings) |  | Returns the grading period settings in a course. |
| [`list`](#list) |  | Returns a list of courses that the requesting user is permitted to view, restricted to those that match the request. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields in a course. |
| [`update`](#update) | ⚠️ | Updates a course. Note: Unlike other fields, `levels` is not cleared if omitted from the request. |
| [`updateGradingPeriodSettings`](#updategradingperiodsettings) | ⚠️ | Updates grading period settings of a course. |

### `create`  ⚠️ write

Creates a course. The user specified in `ownerId` is the owner of the created course and added as a teacher. A non-admin requesting user can only create a course with themselves as the owner. Domain admins can create courses owned by any user within their domain.

```bash
gws classroom courses create --json '{"name":"…","description":"…","teacherFolder":{"title":"…","alternateLink":"…"},"levels":"…","descriptionHeading":"…"}'
```

- Output: `{"id":"…","name":"…","description":"…","teacherFolder":{"id":"…","title":"…","alternateLink":"…"},"ownerId":"…"}`

### `delete`  ⚠️ write

Deletes a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID.

```bash
gws classroom courses delete --params '{"id": "COURSE_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the course to delete. |

### `get`

Returns a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID.

```bash
gws classroom courses get --params '{"id": "COURSE_ID"}'
```

- Output: `{"id":"…","name":"…","description":"…","teacherFolder":{"id":"…","title":"…","alternateLink":"…"},"ownerId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the course to return. |

### `getGradingPeriodSettings`

Returns the grading period settings in a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user isn't permitted to access the grading period settings in the requested course or for access errors. * `NOT_FOUND` if the requested course does not exist.

```bash
gws classroom courses getGradingPeriodSettings --params '{"courseId": "COURSE_ID"}'
```

- Output: `{"gradingPeriods":[{"id":"…","title":"…"}],"applyToExistingCoursework":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course. |

### `list`

Returns a list of courses that the requesting user is permitted to view, restricted to those that match the request. Returned courses are ordered by creation time, with the most recently created coming first. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the query argument is malformed.

```bash
gws classroom courses list
```

- Output: `{"nextPageToken":"…","courses":[{"id":"…","name":"…","description":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseStates` | string[] |  | Restricts returned courses to those in one of the specified states. One of: `COURSE_STATE_UNSPECIFIED`, `ACTIVE`, `ARCHIVED`, `PROVISIONED`, `DECLINED`, `SUSPENDED`. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `studentId` | string |  | Restricts returned courses to those having a student with the specified identifier. |
| `teacherId` | string |  | Restricts returned courses to those having a teacher with the specified identifier. |

### `patch`  ⚠️ write

Updates one or more fields in a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to modify the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID. * `INVALID_ARGUMENT` if invalid fields are specified in the update mask or if no update mask is supplied.

```bash
gws classroom courses patch --params '{"id": "COURSE_ID"}' --json '{"name":"…","description":"…","teacherFolder":{"title":"…","alternateLink":"…"},"levels":"…","descriptionHeading":"…"}'
```

- Output: `{"id":"…","name":"…","description":"…","teacherFolder":{"id":"…","title":"…","alternateLink":"…"},"ownerId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the course to update. |
| `updateMask` | string |  | Mask that identifies which fields on the course to update. |

### `update`  ⚠️ write

Updates a course. Note: Unlike other fields, `levels` is not cleared if omitted from the request. The `UpdateCourse` method only modifies `levels` if it is explicitly provided; otherwise, the existing value is preserved. Use the `PatchCourse` method to clear the `levels` field.

```bash
gws classroom courses update --params '{"id": "COURSE_ID"}' --json '{"name":"…","description":"…","teacherFolder":{"title":"…","alternateLink":"…"},"levels":"…","descriptionHeading":"…"}'
```

- Output: `{"id":"…","name":"…","description":"…","teacherFolder":{"id":"…","title":"…","alternateLink":"…"},"ownerId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the course to update. |

### `updateGradingPeriodSettings`  ⚠️ write

Updates grading period settings of a course. Individual grading periods can be added, removed, or modified using this method. The requesting user and course owner must be eligible to modify Grading Periods. For details, see licensing requirements.

```bash
gws classroom courses updateGradingPeriodSettings --params '{"courseId": "COURSE_ID"}' --json '{"gradingPeriods":[{"title":"…"}],"applyToExistingCoursework":true}'
```

- Output: `{"gradingPeriods":[{"id":"…","title":"…"}],"applyToExistingCoursework":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. The identifier of the course. |
| `updateMask` | string |  | Mask that identifies which fields in the GradingPeriodSettings to update. |
