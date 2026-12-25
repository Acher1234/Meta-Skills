# `gws classroom courses posts addOnAttachments`

Google Classroom API `v1` — resource `courses.posts.addOnAttachments`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.posts.addOnAttachments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates an add-on attachment under a post. |
| [`delete`](#delete) | ⚠️ | Deletes an add-on attachment. |
| [`get`](#get) |  | Returns an add-on attachment. |
| [`list`](#list) |  | Returns all attachments created by an add-on under the post. |
| [`patch`](#patch) | ⚠️ | Updates an add-on attachment. |

### `create`  ⚠️ write

Creates an add-on attachment under a post.

```bash
gws classroom courses posts addOnAttachments create --params '{"courseId": "COURSE_ID", "postId": "POST_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/posts/{postId}/addOnAttachments`
- Body `--json`: `AddOnAttachment` — `title`, `dueDate`, `studentWorkReviewUri`, `courseId`, `teacherViewUri`, `copyHistory`, `postId`, `maxPoints`, …
- Returns: `AddOnAttachment`
- Scopes: `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. The token is passed as a query parameter when the user is redirected from Classroom to the add-on's URL. This authorization token is required for in-Classroom attachment crea… |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which to create the attachment. |

### `delete`  ⚠️ write

Deletes an add-on attachment.

```bash
gws classroom courses posts addOnAttachments delete --params '{"courseId": "COURSE_ID", "postId": "POST_ID", "attachmentId": "ATTACHMENT_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/posts/{postId}/addOnAttachments/{attachmentId}`
- Returns: `Empty`
- Scopes: `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `attachmentId` | path | string | ✓ | Required. Identifier of the attachment. |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |

### `get`

Returns an add-on attachment.

```bash
gws classroom courses posts addOnAttachments get --params '{"courseId": "COURSE_ID", "postId": "POST_ID", "attachmentId": "ATTACHMENT_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/posts/{postId}/addOnAttachments/{attachmentId}`
- Returns: `AddOnAttachment`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `attachmentId` | path | string | ✓ | Required. Identifier of the attachment. |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |

### `list`

Returns all attachments created by an add-on under the post.

```bash
gws classroom courses posts addOnAttachments list --params '{"courseId": "COURSE_ID", "postId": "POST_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/posts/{postId}/addOnAttachments`
- Returns: `ListAddOnAttachmentsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Identifier of the post under the course whose attachments to enumerate. Deprecated, use `item_id` instead. |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` whose attachments should be enumerated. |
| `pageSize` | query | integer |  | The maximum number of attachments to return. |
| `pageToken` | query | string |  | A page token, received from a previous `ListAddOnAttachments` call. |

### `patch`  ⚠️ write

Updates an add-on attachment.

```bash
gws classroom courses posts addOnAttachments patch --params '{"courseId": "COURSE_ID", "postId": "POST_ID", "attachmentId": "ATTACHMENT_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/posts/{postId}/addOnAttachments/{attachmentId}`
- Body `--json`: `AddOnAttachment` — `title`, `dueDate`, `studentWorkReviewUri`, `courseId`, `teacherViewUri`, `copyHistory`, `postId`, `maxPoints`, …
- Returns: `AddOnAttachment`
- Scopes: `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Required. Identifier of the post under which the attachment is attached. |
| `attachmentId` | path | string | ✓ | Required. Identifier of the attachment. |
| `itemId` | query | string |  | Identifier of the post under which the attachment is attached. |
| `updateMask` | query | string |  | Required. Mask that identifies which fields on the attachment to update. The update fails if invalid fields are specified. If a field supports empty values, it can be cleared by specifying it in the update mask and not… |
