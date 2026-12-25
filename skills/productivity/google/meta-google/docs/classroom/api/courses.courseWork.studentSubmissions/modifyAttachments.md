# `gws classroom courses courseWork studentSubmissions modifyAttachments`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `modifyAttachments`  ⚠️ write

Modifies attachments of student submission.

```bash
gws classroom courses courseWork studentSubmissions modifyAttachments --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions/{id}:modifyAttachments`
- Body `--json`: `ModifyAttachmentsRequest` — `addAttachments`
- Returns: `StudentSubmission`
- Scopes: `classroom.coursework.me`, `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the course work. |
| `id` | path | string | ✓ | Identifier of the student submission. |
