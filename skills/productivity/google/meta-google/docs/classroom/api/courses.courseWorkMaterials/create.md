# `gws classroom courses courseWorkMaterials create`

Google Classroom API `v1`. Resource index: [courses.courseWorkMaterials](../courses.courseWorkMaterials.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course, create course work material in the requested course, share a Drive attachment, or for access errors. * `INVALID_ARGUMENT` if the request is malformed or if more than 20 * materials are provided.

```bash
gws classroom courses courseWorkMaterials create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/courseWorkMaterials`
- Body `--json`: `CourseWorkMaterial` — `topicId`, `creatorUserId`, `state`, `courseId`, `scheduledTime`, `materials`, `id`, `assigneeMode`, …
- Returns: `CourseWorkMaterial`
- Scopes: `classroom.courseworkmaterials`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
