# `gws classroom courses courseWork create`

Google Classroom API `v1`. Resource index: [courses.courseWork](../courses.courseWork.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates course work. The resulting course work (and corresponding student submissions) are associated with the Developer Console project of the OAuth client ID used to make the request. Classroom API requests to modify course work and student submissions must be made with an OAuth client ID from the associated Developer Console project.

```bash
gws classroom courses courseWork create --params '{"courseId": "COURSE_ID"}' --json '{"title":"…","description":"…","gradeCategory":{"name":"…","defaultGradeDenominator":1,"weight":1},"state":"PUBLISHED","maxPoints":1}'
```

- Output: `{"id":"…","title":"…","description":"…","gradeCategory":{"id":"…","name":"…","defaultGradeDenominator":1},"state":"PUBLISHED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
