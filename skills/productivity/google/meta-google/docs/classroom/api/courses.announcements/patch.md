# `gws classroom courses announcements patch`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project did not create the corresponding announcement or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `FAILED_PRECONDITION` if the requested announcement has already been deleted.

```bash
gws classroom courses announcements patch --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{"text":"…","individualStudentsOptions":{"studentIds":["…"]},"alternateLink":"…","scheduledTime":"2026-01-01T09:00:00Z","assigneeMode":"ALL_STUDENTS"}'
```

- Output: `{"id":"…","text":"…","individualStudentsOptions":{"studentIds":["…"]},"alternateLink":"…","scheduledTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the announcement. |
| `updateMask` | string |  | Mask that identifies which fields on the announcement to update. |
