# `gws classroom courses announcements get`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or announcement, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or announcement does not exist.

```bash
gws classroom courses announcements get --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/announcements/{id}`
- Returns: `Announcement`
- Scopes: `classroom.announcements`, `classroom.announcements.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |
