# `gws classroom courses courseWork updateRubric`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `updateRubric`  ⚠️ write

Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. Rubric update capabilities are limited once grading has started. The requesting user and course owner must have rubrics creation capabilities. For details, see licensing requirements. This request must be made by the Google Cloud console of the OAuth client ID used to create the parent course work item.

```bash
gws classroom courses courseWork updateRubric --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWork/{courseWorkId}/rubric`
- Body `--json`: `Rubric` — `courseId`, `updateTime`, `id`, `courseWorkId`, `sourceSpreadsheetId`, `creationTime`, `criteria`
- Returns: `Rubric`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. Identifier of the course. |
| `courseWorkId` | path | string | ✓ | Required. Identifier of the course work. |
| `id` | query | string |  | Optional. Identifier of the rubric. |
| `updateMask` | query | string |  | Optional. Mask that identifies which fields on the rubric to update. |
