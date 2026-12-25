# `gws classroom courses delete`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID.

```bash
gws classroom courses delete --params '{"id": "COURSE_ID"}'
```

- HTTP: `DELETE v1/courses/{id}`
- Returns: `Empty`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to delete. |
