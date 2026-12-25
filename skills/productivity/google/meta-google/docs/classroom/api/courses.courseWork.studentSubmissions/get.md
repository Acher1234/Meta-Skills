# `gws classroom courses courseWork studentSubmissions get`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns a student submission.

```bash
gws classroom courses courseWork studentSubmissions get --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions/{id}`
- Returns: `StudentSubmission`
- Scopes: `classroom.coursework.me`, `classroom.coursework.me.readonly`, `classroom.coursework.students`, `classroom.coursework.students.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the course work. |
| `id` | path | string | ✓ | Identifier of the student submission. |
