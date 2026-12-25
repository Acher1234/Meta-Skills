# `gws classroom courses courseWork studentSubmissions turnIn`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `turnIn`  ⚠️ write

Turns in a student submission. Turning in a student submission transfers ownership of attached Drive files to the teacher and may also update the submission state. This may only be called by the student that owns the specified student submission.

```bash
gws classroom courses courseWork studentSubmissions turnIn --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions/{id}:turnIn`
- Body `--json`: `TurnInStudentSubmissionRequest` — 
- Returns: `Empty`
- Scopes: `classroom.coursework.me`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the course work. |
| `id` | path | string | ✓ | Identifier of the student submission. |
