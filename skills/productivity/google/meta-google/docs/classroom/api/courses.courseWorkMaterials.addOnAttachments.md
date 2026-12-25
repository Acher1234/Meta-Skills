# `gws classroom courses courseWorkMaterials addOnAttachments`

Google Classroom API `v1` — resource `courses.courseWorkMaterials.addOnAttachments`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.courseWorkMaterials.addOnAttachments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates an add-on attachment under a post. |
| [`delete`](#delete) | ⚠️ | Deletes an add-on attachment. |
| [`get`](#get) |  | Returns an add-on attachment. |
| [`list`](#list) |  | Returns all attachments created by an add-on under the post. |
| [`patch`](#patch) | ⚠️ | Updates an add-on attachment. |

### `create`  ⚠️ write

Creates an add-on attachment under a post. Requires the add-on to have permission to create new attachments on the post. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWorkMaterials addOnAttachments create --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}' --json '{"title":"…","teacherViewUri":{"uri":"…"},"dueDate":{"month":1,"day":1,"year":1},"studentWorkReviewUri":{"uri":"…"},"dueTime":{"hours":1,"nanos":1,"seconds":1}}'
```

- Output: `{"id":"…","title":"…","teacherViewUri":{"uri":"…"},"copyHistory":[{"postId":"…","courseId":"…","itemId":"…"}],"courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which to create the attachment. |
| `addOnToken` | string |  | Optional. Token that authorizes the request. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |

### `delete`  ⚠️ write

Deletes an add-on attachment. Requires the add-on to have been the original creator of the attachment. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWorkMaterials addOnAttachments delete --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID", "attachmentId": "ATTACHMENT_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `attachmentId` | string | ✓ | Required. Identifier of the attachment. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |

### `get`

Returns an add-on attachment. Requires the add-on requesting the attachment to be the original creator of the attachment. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWorkMaterials addOnAttachments get --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID", "attachmentId": "ATTACHMENT_ID"}'
```

- Output: `{"id":"…","title":"…","teacherViewUri":{"uri":"…"},"copyHistory":[{"postId":"…","courseId":"…","itemId":"…"}],"courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `attachmentId` | string | ✓ | Required. Identifier of the attachment. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |

### `list`

Returns all attachments created by an add-on under the post. Requires the add-on to have active attachments on the post or have permission to create new attachments on the post. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWorkMaterials addOnAttachments list --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- Output: `{"nextPageToken":"…","addOnAttachments":[{"id":"…","title":"…","courseId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` whose attachments should be enumerated. |
| `pageSize` | integer |  | The maximum number of attachments to return. |
| `pageToken` | string |  | A page token, received from a previous `ListAddOnAttachments` call. |
| `postId` | string |  | Optional. Identifier of the post under the course whose attachments to enumerate. |

### `patch`  ⚠️ write

Updates an add-on attachment. Requires the add-on to have been the original creator of the attachment. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWorkMaterials addOnAttachments patch --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID", "attachmentId": "ATTACHMENT_ID"}' --json '{"title":"…","teacherViewUri":{"uri":"…"},"dueDate":{"month":1,"day":1,"year":1},"studentWorkReviewUri":{"uri":"…"},"dueTime":{"hours":1,"nanos":1,"seconds":1}}'
```

- Output: `{"id":"…","title":"…","teacherViewUri":{"uri":"…"},"copyHistory":[{"postId":"…","courseId":"…","itemId":"…"}],"courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the post under which the attachment is attached. |
| `attachmentId` | string | ✓ | Required. Identifier of the attachment. |
| `postId` | string |  | Required. Identifier of the post under which the attachment is attached. |
| `updateMask` | string |  | Required. Mask that identifies which fields on the attachment to update. |
