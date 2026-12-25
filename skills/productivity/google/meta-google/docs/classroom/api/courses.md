# `gws classroom courses`

Google Classroom API `v1` — resource `courses`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`create`](courses/create.md) | ⚠️ | Creates a course. The user specified in `ownerId` is the owner of the created course and added as a teacher. |
| [`delete`](courses/delete.md) | ⚠️ | Deletes a course. |
| [`get`](courses/get.md) |  | Returns a course. |
| [`getGradingPeriodSettings`](courses/getGradingPeriodSettings.md) |  | Returns the grading period settings in a course. |
| [`list`](courses/list.md) |  | Returns a list of courses that the requesting user is permitted to view, restricted to those that match the request. |
| [`patch`](courses/patch.md) | ⚠️ | Updates one or more fields in a course. |
| [`update`](courses/update.md) | ⚠️ | Updates a course. Note: Unlike other fields, `levels` is not cleared if omitted from the request. |
| [`updateGradingPeriodSettings`](courses/updateGradingPeriodSettings.md) | ⚠️ | Updates grading period settings of a course. |
