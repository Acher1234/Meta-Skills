# `gws classroom courses courseWorkMaterials get`

Google Classroom API `v1`. Resource index: [courses.courseWorkMaterials](../courses.courseWorkMaterials.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns a course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or course work material, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or course work material does not exist.

```bash
gws classroom courses courseWorkMaterials get --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWorkMaterials/{id}`
- Returns: `CourseWorkMaterial`
- Scopes: `classroom.courseworkmaterials`, `classroom.courseworkmaterials.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work material. |
