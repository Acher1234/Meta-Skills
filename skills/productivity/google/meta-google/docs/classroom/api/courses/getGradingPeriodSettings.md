# `gws classroom courses getGradingPeriodSettings`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `getGradingPeriodSettings`

Returns the grading period settings in a course. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user isn't permitted to access the grading period settings in the requested course or for access errors. * `NOT_FOUND` if the requested course does not exist.

```bash
gws classroom courses getGradingPeriodSettings --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/gradingPeriodSettings`
- Returns: `GradingPeriodSettings`
- Scopes: `classroom.courses`, `classroom.courses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |
