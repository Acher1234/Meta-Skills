# `gws classroom courses announcements getAddOnContext`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post. To maintain the integrity of its own data and permissions model, an add-on should call this to validate query parameters and the requesting user's role whenever the add-on is opened in an iframe. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses announcements getAddOnContext --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- Output: `{"itemId":"…","studentContext":{"submissionId":"…"},"courseId":"…","supportsStudentWork":true,"postId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Required. Identifier of the course. |
| `itemId` | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `addOnToken` | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | string |  | Optional. The identifier of the attachment. |
| `postId` | string |  | Optional. Deprecated, use `item_id` instead. |
