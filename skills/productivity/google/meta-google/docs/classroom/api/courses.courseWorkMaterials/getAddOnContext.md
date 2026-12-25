# `gws classroom courses courseWorkMaterials getAddOnContext`

Google Classroom API `v1`. Resource index: [courses.courseWorkMaterials](../courses.courseWorkMaterials.md) · syntax and flags: [shared](../../../shared.md).

### `getAddOnContext`

Gets metadata for Classroom add-ons in the context of a specific post. To maintain the integrity of its own data and permissions model, an add-on should call this to validate query parameters and the requesting user's role whenever the add-on is opened in an iframe. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom courses courseWorkMaterials getAddOnContext --params '{"courseId": "COURSE_ID", "itemId": "ITEM_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWorkMaterials/{itemId}/addOnContext`
- Returns: `AddOnContext`
- Scopes: `classroom.addons.student`, `classroom.addons.teacher`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `itemId` | path | string | ✓ | Identifier of the `Announcement`, `CourseWork`, or `CourseWorkMaterial` under which the attachment is attached. |
| `addOnToken` | query | string |  | Optional. Token that authorizes the request. |
| `attachmentId` | query | string |  | Optional. The identifier of the attachment. |
| `postId` | query | string |  | Optional. Deprecated, use `item_id` instead. |
