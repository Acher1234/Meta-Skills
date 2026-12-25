# `gws classroom courses courseWorkMaterials delete`

Google Classroom API `v1`. Resource index: [courses.courseWorkMaterials](../courses.courseWorkMaterials.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a course work material. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work material item.

```bash
gws classroom courses courseWorkMaterials delete --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_MATERIAL_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/courseWorkMaterials/{id}`
- Returns: `Empty`
- Scopes: `classroom.courseworkmaterials`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the course work material to delete. |
