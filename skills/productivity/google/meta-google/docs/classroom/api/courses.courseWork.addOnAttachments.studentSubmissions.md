# `gws classroom courses courseWork addOnAttachments studentSubmissions`

Google Classroom API `v1` — resource `courses.courseWork.addOnAttachments.studentSubmissions`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.courseWork.addOnAttachments.studentSubmissions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns a student submission for an add-on attachment. |
| [`list`](#list) |  | Returns a list of student submissions that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates data associated with an add-on attachment submission. |

### `get`

Returns a student submission for an add-on attachment. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWork addOnAttachments studentSubmissions get --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID", "attachmentId": "ATTACHMENT_ID", "submissionId": "SUBMISSION_ID"}'
```

- Output: `{"id":"…","postSubmissionState":"NEW","courseWorkSubmissionId":"…","pointsEarned":1,"userId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `attachmentId` | string | ✓ | Required. Identifier of the attachment. |
| `submissionId` | string | ✓ | Required. Identifier of the student’s submission. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |

### `list`

Returns a list of student submissions that the requester is permitted to view. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWork addOnAttachments studentSubmissions list --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID", "attachmentId": "ATTACHMENT_ID"}'
```

- Output: `{"nextPageToken":"…","addOnAttachmentStudentSubmissions":[{"id":"…","postSubmissionState":"NEW","courseWorkSubmissionId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Required. Identifier of the `CourseWork` under which the attachment is attached. |
| `attachmentId` | string | ✓ | Required. Identifier of the add-on attachment. |
| `pageSize` | integer |  | Optional. Maximum number of submissions to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous `ListAddOnAttachmentStudentSubmissions` call. |

### `patch`  ⚠️ write

Updates data associated with an add-on attachment submission. Requires the add-on to have been the original creator of the attachment and the attachment to have a positive `max_points` value set. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if one of the identified resources does not exist.

```bash
gws classroom courses courseWork addOnAttachments studentSubmissions patch --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID", "attachmentId": "ATTACHMENT_ID", "submissionId": "SUBMISSION_ID"}' --json '{"postSubmissionState":"NEW","pointsEarned":1}'
```

- Output: `{"id":"…","postSubmissionState":"NEW","courseWorkSubmissionId":"…","pointsEarned":1,"userId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `attachmentId` | string | ✓ | Required. Identifier of the attachment. |
| `submissionId` | string | ✓ | Required. Identifier of the student's submission. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |
| `updateMask` | string |  | Required. Mask that identifies which fields on the attachment to update. |
