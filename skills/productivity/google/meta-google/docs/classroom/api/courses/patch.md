# `gws classroom courses patch`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields in a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to modify the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID. * `INVALID_ARGUMENT` if invalid fields are specified in the update mask or if no update mask is supplied.

```bash
gws classroom courses patch --params '{"id": "COURSE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{id}`
- Body `--json`: `Course` — `teacherFolder`, `description`, `ownerId`, `creationTime`, `calendarId`, `updateTime`, `levels`, `descriptionHeading`, …
- Returns: `Course`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to update. |
| `updateMask` | query | string |  | Mask that identifies which fields on the course to update. |
