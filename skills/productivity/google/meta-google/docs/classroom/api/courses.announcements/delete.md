# `gws classroom courses announcements delete`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes an announcement. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding announcement item.

```bash
gws classroom courses announcements delete --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the announcement to delete. |
