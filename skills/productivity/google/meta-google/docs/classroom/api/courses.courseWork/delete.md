# `gws classroom courses courseWork delete`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a course work. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work item. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project did not create the corresponding course work, if the requesting user is not permitted to delete the requested course or for access errors.…

```bash
gws classroom courses courseWork delete --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/courseWork/{id}`
- Returns: `Empty`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work to delete. |
