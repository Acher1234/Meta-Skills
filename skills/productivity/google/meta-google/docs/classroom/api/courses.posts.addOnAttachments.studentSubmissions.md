# `gws classroom courses posts addOnAttachments studentSubmissions`

Google Classroom API `v1` — resource `courses.posts.addOnAttachments.studentSubmissions`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.posts.addOnAttachments.studentSubmissions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns a student submission for an add-on attachment. |
| [`patch`](#patch) | ⚠️ | Updates data associated with an add-on attachment submission. |

### `get`

Returns a student submission for an add-on attachment.

```bash
gws classroom courses posts addOnAttachments studentSubmissions get --params '{"courseId": "COURSE_ID", "postId": "POST_ID", "attachmentId": "ATTACHMENT_ID", "submissionId": "SUBMISSION_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/posts/{postId}/addOnAttachments/{attachmentId}/studentSubmissions/{submissionId}`
- Returns: `AddOnAttachmentStudentSubmission`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`, `classroom.coursework.me`, `classroom.coursework.me.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `attachmentId` | path | string | ✓ | Required. Identifier of the attachment. |
| `submissionId` | path | string | ✓ | Required. Identifier of the student’s submission. |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |

### `patch`  ⚠️ write

Updates data associated with an add-on attachment submission.

```bash
gws classroom courses posts addOnAttachments studentSubmissions patch --params '{"courseId": "COURSE_ID", "postId": "POST_ID", "attachmentId": "ATTACHMENT_ID", "submissionId": "SUBMISSION_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/posts/{postId}/addOnAttachments/{attachmentId}/studentSubmissions/{submissionId}`
- Body `--json`: `AddOnAttachmentStudentSubmission` — `postSubmissionState`, `pointsEarned`, `courseWorkSubmissionId`, `id`, `userId`
- Returns: `AddOnAttachmentStudentSubmission`
- Scopes: `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `attachmentId` | path | string | ✓ | Required. Identifier of the attachment. |
| `submissionId` | path | string | ✓ | Required. Identifier of the student's submission. |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `updateMask` | query | string |  | Required. Mask that identifies which fields on the attachment to update. The update fails if invalid fields are specified. If a field supports empty values, it can be cleared by specifying it in the update mask and not… |
