# `gws classroom courses courseWorkMaterials`

Google Classroom API `v1` — resource `courses.courseWorkMaterials`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.courseWorkMaterials.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a course work material. |
| [`delete`](#delete) | ⚠️ | Deletes a course work material. |
| [`get`](#get) |  | Returns a course work material. |
| [`getAddOnContext`](#getaddoncontext) |  | Gets metadata for Classroom add-ons in the context of a specific post. |
| [`list`](#list) |  | Returns a list of course work material that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields of a course work material. |

### `create`  ⚠️ write

Creates a course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course, create course work material in the requested course, share a Drive attachment, or for access errors. * `INVALID_ARGUMENT` if the request is malformed or if more than 20 * materials are provided.

```bash
gws classroom courses courseWorkMaterials create --params '{"courseId": "COURSE_ID"}' --json '{"title":"…","description":"…","state":"PUBLISHED","scheduledTime":"2026-01-01T09:00:00Z","assigneeMode":"ALL_STUDENTS"}'
```

- Output: `{"id":"…","title":"…","description":"…","topicId":"…","creatorUserId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |

### `delete`  ⚠️ write

Deletes a course work material. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work material item.

```bash
gws classroom courses courseWorkMaterials delete --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the course work material to delete. |

### `get`

Returns a course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or course work material, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or course work material does not exist.

```bash
gws classroom courses courseWorkMaterials get --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}'
```

- Output: `{"id":"…","title":"…","description":"…","topicId":"…","creatorUserId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the course work material. |

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post. To maintain the integrity of its own data and permissions model, an add-on should call this to validate query parameters and the requesting user's role whenever the add-on is opened in an iframe. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses courseWorkMaterials getAddOnContext --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- Output: `{"itemId":"…","studentContext":{"submissionId":"…"},"courseId":"…","supportsStudentWork":true,"postId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `addOnToken` | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | string |  | Optional. The identifier of the attachment. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |

### `list`

Returns a list of course work material that the requester is permitted to view. Course students may only view `PUBLISHED` course work material. Course teachers and domain administrators may view all course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors.

```bash
gws classroom courses courseWorkMaterials list --params '{"courseId": "COURSE_ID"}'
```

- Output: `{"courseWorkMaterial":[{"id":"…","title":"…","description":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkMaterialStates` | string[] |  | Restriction on the work status to return. One of: `COURSEWORK_MATERIAL_STATE_UNSPECIFIED`, `PUBLISHED`, `DRAFT`, `DELETED`. |
| `materialDriveId` | string |  | Optional filtering for course work material with at least one Drive material whose ID matches the provided string. |
| `materialLink` | string |  | Optional filtering for course work material with at least one link material whose URL partially matches the provided string. |
| `orderBy` | string |  | Optional sort ordering for results. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates one or more fields of a course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `FAILED_PRECONDITION` if the requested course work material has already been deleted. * `NOT_FOUND` if the requested course or course work material does not exist

```bash
gws classroom courses courseWorkMaterials patch --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}' --json '{"title":"…","description":"…","state":"PUBLISHED","scheduledTime":"2026-01-01T09:00:00Z","assigneeMode":"ALL_STUDENTS"}'
```

- Output: `{"id":"…","title":"…","description":"…","topicId":"…","creatorUserId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the course work material. |
| `updateMask` | string |  | Mask that identifies which fields on the course work material to update. |
