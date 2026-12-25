# `gws classroom courses announcements modifyAssignees`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `modifyAssignees`  ⚠️ write

Modifies assignee mode and options of an announcement. Only a teacher of the course that contains the announcement may call this method. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or course work or for access errors. * `INVALID_ARGUMENT` if the request is malformed.

```bash
gws classroom courses announcements modifyAssignees --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{"modifyIndividualStudentsOptions":{"addStudentIds":["…"],"removeStudentIds":["…"]},"assigneeMode":"ALL_STUDENTS"}'
```

- Output: `{"id":"…","text":"…","individualStudentsOptions":{"studentIds":["…"]},"alternateLink":"…","scheduledTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the announcement. |
