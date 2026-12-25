# `gws classroom courses courseWork studentSubmissions patch`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of a student submission. See google.classroom.v1.StudentSubmission for details of which fields may be updated and who may change them. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work item or an add-on attachment with Grade Sync enabled on the corresponding course work item.

```bash
gws classroom courses courseWork studentSubmissions patch --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions/{id}`
- Body `--json`: `StudentSubmission` — `assignmentSubmission`, `alternateLink`, `creationTime`, `associatedWithDeveloper`, `courseWorkType`, `late`, `courseWorkId`, `draftGrade`, …
- Returns: `StudentSubmission`
- Scopes: `classroom.coursework.me`, `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the course work. |
| `id` | path | string | ✓ | Identifier of the student submission. |
| `updateMask` | query | string |  | Mask that identifies which fields on the student submission to update. |
