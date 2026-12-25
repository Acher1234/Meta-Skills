# `gws classroom courses courseWork studentSubmissions patch`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of a student submission.

```bash
gws classroom courses courseWork studentSubmissions patch --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions/{id}`
- Body `--json`: `StudentSubmission` — `draftRubricGrades`, `assignmentSubmission`, `multipleChoiceSubmission`, `courseWorkId`, `late`, `associatedWithDeveloper`, `courseId`, `shortAnswerSubmission`, …
- Returns: `StudentSubmission`
- Scopes: `classroom.coursework.me`, `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the course work. |
| `id` | path | string | ✓ | Identifier of the student submission. |
| `updateMask` | query | string |  | Mask that identifies which fields on the student submission to update. |
