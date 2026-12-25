# `gws classroom courses get`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors. * `NOT_FOUND` if no course exists with the requested ID.

```bash
gws classroom courses get --params '{"id": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{id}`
- Returns: `Course`
- Scopes: `classroom.courses`, `classroom.courses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the course to return. |
