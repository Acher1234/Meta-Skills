# `gws classroom courses update`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a course. Note: Unlike other fields, `levels` is not cleared if omitted from the request. The `UpdateCourse` method only modifies `levels` if it is explicitly provided; otherwise, the existing value is preserved. Use the `PatchCourse` method to clear the `levels` field.

```bash
gws classroom courses update --params '{"id": "COURSE_ID"}' --json '{…}'
```

- HTTP: `PUT v1/courses/{id}`
- Body `--json`: `Course` — `teacherFolder`, `description`, `ownerId`, `creationTime`, `calendarId`, `updateTime`, `levels`, `descriptionHeading`, …
- Returns: `Course`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to update. |
