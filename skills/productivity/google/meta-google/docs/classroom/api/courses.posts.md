# `gws classroom courses posts`

Google Classroom API `v1` — resource `courses.posts`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.posts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getAddOnContext`](#getaddoncontext) |  | Gets metadata for Classroom add-ons in the context of a specific post. |

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post. To maintain the integrity of its own data and permissions model, an add-on should call this to validate query parameters and the requesting user's role whenever the add-on is opened in an iframe. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses posts getAddOnContext --params '{"courseId": "COURSE_ID", "postId": "POST_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/posts/{postId}/addOnContext`
- Returns: `AddOnContext`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `postId` | path | string | ✓ | Optional. Deprecated, use `item_id` instead. |
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | query | string |  | Optional. The identifier of the attachment. |
| `itemId` | query | string |  | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
