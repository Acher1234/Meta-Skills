# `gws classroom courses`

Google Classroom API `v1` — resource `courses`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a course. The user specified in `ownerId` is the owner of the created course and added as a teacher. A non-admi… |
| [`delete`](#delete) | ⚠️ | Deletes a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not pe… |
| [`get`](#get) |  | Returns a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not pe… |
| [`getGradingPeriodSettings`](#getgradingperiodsettings) |  | Returns the grading period settings in a course. |
| [`list`](#list) |  | Returns a list of courses that the requesting user is permitted to view, restricted to those that match the request. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields in a course. |
| [`update`](#update) | ⚠️ | Updates a course. Note: Unlike other fields, `levels` is not cleared if omitted from the request. The `UpdateCourse` me… |
| [`updateGradingPeriodSettings`](#updategradingperiodsettings) | ⚠️ | Updates grading period settings of a course. |

### `create`  ⚠️ write

Creates a course. The user specified in `ownerId` is the owner of the created course and added as a teacher. A non-admin requesting user can only create a course with themselves as the owner. Domain admins can create courses owned by any user within their domain. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create courses or for a…

```bash
gws classroom courses create --json '{…}'
```

- HTTP: `POST v1/courses`
- Body `--json`: `Course` — `guardiansEnabled`, `levels`, `courseState`, `section`, `courseMaterialSets`, `calendarId`, `description`, `teacherGroupEmail`, …
- Returns: `Course`
- Scopes: `classroom.courses`

### `delete`  ⚠️ write

Deletes a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID.

```bash
gws classroom courses delete --params '{"id": "COURSE_ID"}'
```

- HTTP: `DELETE v1/courses/{id}`
- Returns: `Empty`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to delete. |

### `get`

Returns a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID.

```bash
gws classroom courses get --params '{"id": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{id}`
- Returns: `Course`
- Scopes: `classroom.courses`, `classroom.courses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to return. |

### `getGradingPeriodSettings`

Returns the grading period settings in a course.

```bash
gws classroom courses getGradingPeriodSettings --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/gradingPeriodSettings`
- Returns: `GradingPeriodSettings`
- Scopes: `classroom.courses`, `classroom.courses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |

### `list`

Returns a list of courses that the requesting user is permitted to view, restricted to those that match the request.

```bash
gws classroom courses list
```

- HTTP: `GET v1/courses`
- Returns: `ListCoursesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.courses`, `classroom.courses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseStates` | query | string[] |  | Restricts returned courses to those in one of the specified states. One of: `COURSE_STATE_UNSPECIFIED`, `ACTIVE`, `ARCHIVED`, `PROVISIONED`, `DECLINED`, `SUSPENDED`. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `studentId` | query | string |  | Restricts returned courses to those having a student with the specified identifier. |
| `teacherId` | query | string |  | Restricts returned courses to those having a teacher with the specified identifier. |

### `patch`  ⚠️ write

Updates one or more fields in a course.

```bash
gws classroom courses patch --params '{"id": "COURSE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{id}`
- Body `--json`: `Course` — `guardiansEnabled`, `levels`, `courseState`, `section`, `courseMaterialSets`, `calendarId`, `description`, `teacherGroupEmail`, …
- Returns: `Course`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to update. |
| `updateMask` | query | string |  | Mask that identifies which fields on the course to update. |

### `update`  ⚠️ write

Updates a course. Note: Unlike other fields, `levels` is not cleared if omitted from the request. The `UpdateCourse` method only modifies `levels` if it is explicitly provided; otherwise, the existing value is preserved. Use the `PatchCourse` method to clear the `levels` field. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to modify t…

```bash
gws classroom courses update --params '{"id": "COURSE_ID"}' --json '{…}'
```

- HTTP: `PUT v1/courses/{id}`
- Body `--json`: `Course` — `guardiansEnabled`, `levels`, `courseState`, `section`, `courseMaterialSets`, `calendarId`, `description`, `teacherGroupEmail`, …
- Returns: `Course`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to update. |

### `updateGradingPeriodSettings`  ⚠️ write

Updates grading period settings of a course.

```bash
gws classroom courses updateGradingPeriodSettings --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/gradingPeriodSettings`
- Body `--json`: `GradingPeriodSettings` — `applyToExistingCoursework`, `gradingPeriods`
- Returns: `GradingPeriodSettings`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |
| `updateMask` | query | string |  | Mask that identifies which fields in the GradingPeriodSettings to update. |
