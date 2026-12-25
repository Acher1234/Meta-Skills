# `gws classroom courses courseWork patch`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of a course work. See google.classroom.v1.CourseWork for details of which fields may be updated and who may change them. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work item or an add-on attachment on the corresponding course work item.

```bash
gws classroom courses courseWork patch --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWork/{id}`
- Body `--json`: `CourseWork` — `gradeCategory`, `assignment`, `state`, `maxPoints`, `updateTime`, `alternateLink`, `creationTime`, `materials`, …
- Returns: `CourseWork`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work. |
| `updateMask` | query | string |  | Mask that identifies which fields on the course work to update. |
