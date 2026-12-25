# `gws classroom courses announcements modifyAssignees`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `modifyAssignees`  ⚠️ write

Modifies assignee mode and options of an announcement. Only a teacher of the course that contains the announcement may call this method. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or course work or for access errors. * `INVALID_ARGUMENT` if the request is malformed.

```bash
gws classroom courses announcements modifyAssignees --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/announcements/{id}:modifyAssignees`
- Body `--json`: `ModifyAnnouncementAssigneesRequest` — `modifyIndividualStudentsOptions`, `assigneeMode`
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |
