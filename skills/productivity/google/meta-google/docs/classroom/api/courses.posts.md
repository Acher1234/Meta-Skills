# `gws classroom courses posts`

Google Classroom API `v1` — resource `courses.posts`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.posts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getAddOnContext`](#getaddoncontext) |  | Gets metadata for Classroom add-ons in the context of a specific post. |

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post. To maintain the integrity of its own data and permissions model, an add-on should call this to validate query parameters and the requesting user's role whenever the add-on is opened in an iframe. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses posts getAddOnContext --params '{"courseId": "COURSE_ID", "postId": "POST_ID"}'
```

- Output: `{"itemId":"…","studentContext":{"submissionId":"…"},"courseId":"…","supportsStudentWork":true,"postId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `postId` | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `addOnToken` | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | string |  | Optional. The identifier of the attachment. |
| `itemId` | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
