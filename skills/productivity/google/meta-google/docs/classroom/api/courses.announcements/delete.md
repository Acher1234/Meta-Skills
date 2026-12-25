# `gws classroom courses announcements delete`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes an announcement. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding announcement item. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project did not create the corresponding announcement, if the requesting user is not permitted to delete the requested course or for access err…

```bash
gws classroom courses announcements delete --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/announcements/{id}`
- Returns: `Empty`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement to delete. |
