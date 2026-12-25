# `gws classroom courses announcements getAddOnContext`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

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
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. The token is passed as a query parameter when the user is redirected from Classroom to the add-on's URL. The authorization token is required when neither of the following is… |
| `attachmentId` | query | string |  | Optional. The identifier of the attachment. This field is required for all requests except when the user is in the Attachment Discovery iframe. |
| `postId` | query | string |  | Optional. Deprecated, use `item_id` instead. |
