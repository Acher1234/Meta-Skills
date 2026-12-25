# `gws classroom courses courseWork studentSubmissions patch`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of a student submission. See google.classroom.v1.StudentSubmission for details of which fields may be updated and who may change them. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work item or an add-on attachment with Grade Sync enabled on the corresponding course work item.

```bash
gws classroom courses courseWork studentSubmissions patch --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID", "id": "STUDENT_SUBMISSION_ID"}' --json '{"alternateLink":"…","associatedWithDeveloper":true,"courseWorkType":"ASSIGNMENT","late":true,"draftGrade":1}'
```

- Output: `{"id":"…","alternateLink":"…","creationTime":"2026-01-01T09:00:00Z","associatedWithDeveloper":true,"courseWorkType":"ASSIGNMENT"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | string | ✓ | Identifier of the course work. |
| `id` | string | ✓ | Identifier of the student submission. |
| `updateMask` | string |  | Mask that identifies which fields on the student submission to update. |
