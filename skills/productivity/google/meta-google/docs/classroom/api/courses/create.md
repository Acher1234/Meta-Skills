# `gws classroom courses create`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a course. The user specified in `ownerId` is the owner of the created course and added as a teacher. A non-admin requesting user can only create a course with themselves as the owner. Domain admins can create courses owned by any user within their domain.

```bash
gws classroom courses create --json '{…}'
```

- HTTP: `POST v1/courses`
- Body `--json`: `Course` — `teacherFolder`, `description`, `ownerId`, `creationTime`, `calendarId`, `updateTime`, `levels`, `descriptionHeading`, …
- Returns: `Course`
- Scopes: `classroom.courses`
