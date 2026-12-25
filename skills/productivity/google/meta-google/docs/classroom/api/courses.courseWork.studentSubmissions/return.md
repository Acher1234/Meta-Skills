# `gws classroom courses courseWork studentSubmissions return`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `return`  ⚠️ write

Returns a student submission. Returning a student submission transfers ownership of attached Drive files to the student and may also update the submission state. Unlike the Classroom application, returning a student submission does not set assignedGrade to the draftGrade value. Only a teacher of the course that contains the requested student submission may call this method.

```bash
gws classroom courses courseWork studentSubmissions return --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions/{id}:return`
- Body `--json`: `ReturnStudentSubmissionRequest` — 
- Returns: `Empty`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the course work. |
| `id` | path | string | ✓ | Identifier of the student submission. |
