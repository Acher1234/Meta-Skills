# `gws classroom courses courseWork getAddOnContext`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post.

```bash
gws classroom courses courseWork getAddOnContext --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWork/{itemId}/addOnContext`
- Returns: `AddOnContext`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `itemId` | path | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | query | string |  | Optional. The identifier of the attachment. |
| `postId` | query | string |  | Optional. Deprecated, use `item_id` instead. |
