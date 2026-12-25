# `gws classroom courses courseWork get`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns course work. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or course work, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or course work does not exist.

```bash
gws classroom courses courseWork get --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_ID"}'
```

- Output: `{"id":"…","title":"…","description":"…","gradeCategory":{"id":"…","name":"…","defaultGradeDenominator":1},"state":"PUBLISHED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the course work. |
