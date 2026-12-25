# `gws classroom courses courseWork create`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates course work. The resulting course work (and corresponding student submissions) are associated with the Developer Console project of the OAuth client ID used to make the request. Classroom API requests to modify course work and student submissions must be made with an OAuth client ID from the associated Developer Console project. This method returns the following error codes: * `PERMISSION…

```bash
gws classroom courses courseWork create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWork`
- Body `--json`: `CourseWork` — `id`, `creatorUserId`, `assigneeMode`, `submissionModificationMode`, `workType`, `materials`, `title`, `multipleChoiceQuestion`, …
- Returns: `CourseWork`
- Scopes: `classroom.coursework.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
