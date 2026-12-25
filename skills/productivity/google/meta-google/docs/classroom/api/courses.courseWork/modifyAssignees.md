# `gws classroom courses courseWork modifyAssignees`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `modifyAssignees`  ⚠️ write

Modifies assignee mode and options of a coursework. Only a teacher of the course that contains the coursework may call this method. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or course work or for access errors. * `INVALID_ARGUMENT` if the request is malformed.

```bash
gws classroom courses courseWork modifyAssignees --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_ID"}' --json '{"modifyIndividualStudentsOptions":{"addStudentIds":["…"],"removeStudentIds":["…"]},"assigneeMode":"ALL_STUDENTS"}'
```

- Output: `{"id":"…","title":"…","description":"…","gradeCategory":{"id":"…","name":"…","defaultGradeDenominator":1},"state":"PUBLISHED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the coursework. |
