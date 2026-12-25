# `gws classroom courses courseWorkMaterials`

Google Classroom API `v1` — resource `courses.courseWorkMaterials`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.courseWorkMaterials.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a course work material. |
| [`delete`](#delete) | ⚠️ | Deletes a course work material. |
| [`get`](#get) |  | Returns a course work material. |
| [`getAddOnContext`](#getaddoncontext) |  | Gets metadata for Classroom add-ons in the context of a specific post. |
| [`list`](#list) |  | Returns a list of course work material that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields of a course work material. |

### `create`  ⚠️ write

Creates a course work material.

```bash
gws classroom courses courseWorkMaterials create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWorkMaterials`
- Body `--json`: `CourseWorkMaterial` — `topicId`, `creationTime`, `creatorUserId`, `description`, `title`, `courseId`, `updateTime`, `id`, …
- Returns: `CourseWorkMaterial`
- Scopes: `classroom.courseworkmaterials`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |

### `delete`  ⚠️ write

Deletes a course work material.

```bash
gws classroom courses courseWorkMaterials delete --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/courseWorkMaterials/{id}`
- Returns: `Empty`
- Scopes: `classroom.courseworkmaterials`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work material to delete. |

### `get`

Returns a course work material.

```bash
gws classroom courses courseWorkMaterials get --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWorkMaterials/{id}`
- Returns: `CourseWorkMaterial`
- Scopes: `classroom.courseworkmaterials`, `classroom.courseworkmaterials.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work material. |

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post.

```bash
gws classroom courses courseWorkMaterials getAddOnContext --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWorkMaterials/{itemId}/addOnContext`
- Returns: `AddOnContext`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `itemId` | path | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. The token is passed as a query parameter when the user is redirected from Classroom to the add-on's URL. The authorization token is required when neither of the following is… |
| `attachmentId` | query | string |  | Optional. The identifier of the attachment. This field is required for all requests except when the user is in the Attachment Discovery iframe. |
| `postId` | query | string |  | Optional. Deprecated, use `item_id` instead. |

### `list`

Returns a list of course work material that the requester is permitted to view.

```bash
gws classroom courses courseWorkMaterials list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWorkMaterials`
- Returns: `ListCourseWorkMaterialResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.courseworkmaterials`, `classroom.courseworkmaterials.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkMaterialStates` | query | string[] |  | Restriction on the work status to return. One of: `COURSEWORK_MATERIAL_STATE_UNSPECIFIED`, `PUBLISHED`, `DRAFT`, `DELETED`. |
| `materialDriveId` | query | string |  | Optional filtering for course work material with at least one Drive material whose ID matches the provided string. |
| `materialLink` | query | string |  | Optional filtering for course work material with at least one link material whose URL partially matches the provided string. |
| `orderBy` | query | string |  | Optional sort ordering for results. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates one or more fields of a course work material.

```bash
gws classroom courses courseWorkMaterials patch --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWorkMaterials/{id}`
- Body `--json`: `CourseWorkMaterial` — `topicId`, `creationTime`, `creatorUserId`, `description`, `title`, `courseId`, `updateTime`, `id`, …
- Returns: `CourseWorkMaterial`
- Scopes: `classroom.courseworkmaterials`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work material. |
| `updateMask` | query | string |  | Mask that identifies which fields on the course work material to update. |
