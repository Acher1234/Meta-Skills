# `gws classroom courses courseWorkMaterials patch`

Google Classroom API `v1`. Resource index: [courses.courseWorkMaterials](../courses.courseWorkMaterials.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of a course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `FAILED_PRECONDITION` if the requested course work material has already been deleted. * `NOT_FOUND` if the requested course or course work material does not exist

```bash
gws classroom courses courseWorkMaterials patch --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/courseWorkMaterials/{id}`
- Body `--json`: `CourseWorkMaterial` — `topicId`, `creatorUserId`, `state`, `courseId`, `scheduledTime`, `materials`, `id`, `assigneeMode`, …
- Returns: `CourseWorkMaterial`
- Scopes: `classroom.courseworkmaterials`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work material. |
| `updateMask` | query | string |  | Mask that identifies which fields on the course work material to update. |
