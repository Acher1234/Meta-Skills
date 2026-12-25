# `gws classroom courses announcements modifyAssignees`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `modifyAssignees`  ⚠️ write

Modifies assignee mode and options of an announcement.

```bash
gws classroom courses announcements modifyAssignees --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/announcements/{id}:modifyAssignees`
- Body `--json`: `ModifyAnnouncementAssigneesRequest` — `assigneeMode`, `modifyIndividualStudentsOptions`
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |
