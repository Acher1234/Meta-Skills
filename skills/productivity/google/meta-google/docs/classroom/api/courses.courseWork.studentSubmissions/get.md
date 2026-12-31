# `gws classroom courses courseWork studentSubmissions get`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns a student submission. * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course, course work, or student submission or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course, course work, or student submission does not exist.

```bash
gws classroom courses courseWork studentSubmissions get --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}'
```

- Output: `{"id":"…","alternateLink":"…","creationTime":"2026-01-01T09:00:00Z","associatedWithDeveloper":true,"courseWorkType":"ASSIGNMENT"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | string | ✓ | Identifier of the course work. |
| `id` | string | ✓ | Identifier of the student submission. |
