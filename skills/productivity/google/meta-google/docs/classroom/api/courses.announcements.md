# `gws classroom courses announcements`

Google Classroom API `v1` — resource `courses.announcements`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.announcements.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates an announcement. |
| [`delete`](#delete) | ⚠️ | Deletes an announcement. |
| [`get`](#get) |  | Returns an announcement. |
| [`getAddOnContext`](#getaddoncontext) |  | Gets metadata for Classroom add-ons in the context of a specific post. |
| [`list`](#list) |  | Returns a list of announcements that the requester is permitted to view. |
| [`modifyAssignees`](#modifyassignees) | ⚠️ | Modifies assignee mode and options of an announcement. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields of an announcement. |

### `create`  ⚠️ write

Creates an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course, create announcements in the requested course, share a Drive attachment, or for access errors.

```bash
gws classroom courses announcements create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/announcements`
- Body `--json`: `Announcement` — `individualStudentsOptions`, `text`, `alternateLink`, `scheduledTime`, `updateTime`, `creationTime`, `materials`, `creatorUserId`, …
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |

### `delete`  ⚠️ write

Deletes an announcement. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding announcement item.

```bash
gws classroom courses announcements delete --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/announcements/{id}`
- Returns: `Empty`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement to delete. |

### `get`

Returns an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or announcement, or for access errors.

```bash
gws classroom courses announcements get --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/announcements/{id}`
- Returns: `Announcement`
- Scopes: `classroom.announcements`, `classroom.announcements.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post.

```bash
gws classroom courses announcements getAddOnContext --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/announcements/{itemId}/addOnContext`
- Returns: `AddOnContext`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `itemId` | path | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | query | string |  | Optional. The identifier of the attachment. |
| `postId` | query | string |  | Optional. Deprecated, use `item_id` instead. |

### `list`

Returns a list of announcements that the requester is permitted to view.

```bash
gws classroom courses announcements list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/announcements`
- Returns: `ListAnnouncementsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.announcements`, `classroom.announcements.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `announcementStates` | query | string[] |  | Restriction on the `state` of announcements returned. One of: `ANNOUNCEMENT_STATE_UNSPECIFIED`, `PUBLISHED`, `DRAFT`, `DELETED`. |
| `orderBy` | query | string |  | Optional sort ordering for results. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `modifyAssignees`  ⚠️ write

Modifies assignee mode and options of an announcement.

```bash
gws classroom courses announcements modifyAssignees --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/announcements/{id}:modifyAssignees`
- Body `--json`: `ModifyAnnouncementAssigneesRequest` — `modifyIndividualStudentsOptions`, `assigneeMode`
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |

### `patch`  ⚠️ write

Updates one or more fields of an announcement.

```bash
gws classroom courses announcements patch --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/announcements/{id}`
- Body `--json`: `Announcement` — `individualStudentsOptions`, `text`, `alternateLink`, `scheduledTime`, `updateTime`, `creationTime`, `materials`, `creatorUserId`, …
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |
| `updateMask` | query | string |  | Mask that identifies which fields on the announcement to update. |
