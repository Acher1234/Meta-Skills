# `gws classroom courses announcements create`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course, create announcements in the requested course, share a Drive attachment, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course does not exist.

```bash
gws classroom courses announcements create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/announcements`
- Body `--json`: `Announcement` — `individualStudentsOptions`, `text`, `alternateLink`, `scheduledTime`, `updateTime`, `creationTime`, `materials`, `creatorUserId`, …
- Returns: `Announcement`
- Scopes: `classroom.announcements`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
