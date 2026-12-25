# `gws classroom courses announcements patch`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of an announcement.

```bash
gws classroom courses announcements patch --params '{"courseId": "COURSE_ID", "id": "ANNOUNCEMENT_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/announcements/{id}`
- Body `--json`: `Announcement` — `creatorUserId`, `materials`, `state`, `individualStudentsOptions`, `creationTime`, `id`, `text`, `assigneeMode`, …
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the announcement. |
| `updateMask` | query | string |  | Mask that identifies which fields on the announcement to update. |
