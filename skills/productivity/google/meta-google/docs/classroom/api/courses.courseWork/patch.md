# `gws classroom courses courseWork patch`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates one or more fields of a course work. See google.classroom.v1.CourseWork for details of which fields may be updated and who may change them. This request must be made by the Developer Console project of the OAuth client ID used to create the corresponding course work item or an add-on attachment on the corresponding course work item.

```bash
gws classroom courses courseWork patch --params '{"courseId": "COURSE_ID", "id": "COURSE_WORK_ID"}' --json '{"title":"…","description":"…","gradeCategory":{"name":"…","defaultGradeDenominator":1,"weight":1},"state":"PUBLISHED","maxPoints":1}'
```

- Output: `{"id":"…","title":"…","description":"…","gradeCategory":{"id":"…","name":"…","defaultGradeDenominator":1},"state":"PUBLISHED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | string | ✓ | Identifier of the course work. |
| `updateMask` | string |  | Mask that identifies which fields on the course work to update. |
