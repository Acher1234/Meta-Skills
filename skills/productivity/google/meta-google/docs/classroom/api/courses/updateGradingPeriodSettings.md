# `gws classroom courses updateGradingPeriodSettings`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `updateGradingPeriodSettings`  ⚠️ write

Updates grading period settings of a course. Individual grading periods can be added, removed, or modified using this method. The requesting user and course owner must be eligible to modify Grading Periods. For details, see licensing requirements.

```bash
gws classroom courses updateGradingPeriodSettings --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/gradingPeriodSettings`
- Body `--json`: `GradingPeriodSettings` — `gradingPeriods`, `applyToExistingCoursework`
- Returns: `GradingPeriodSettings`
- Scopes: `classroom.courses`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |
| `updateMask` | query | string |  | Mask that identifies which fields in the GradingPeriodSettings to update. |
