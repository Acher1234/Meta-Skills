# `gws classroom courses announcements get`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or announcement, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or announcement does not exist.

```bash
gws classroom courses announcements get --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}'
```

- Output: `{"id":"…","text":"…","individualStudentsOptions":{"studentIds":["…"]},"alternateLink":"…","scheduledTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the announcement. |
