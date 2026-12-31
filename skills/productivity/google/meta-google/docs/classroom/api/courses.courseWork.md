# `gws classroom courses courseWork`

Google Classroom API `v1` — resource `courses.courseWork`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.courses.courseWork.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`create`](courses.courseWork/create.md) | ⚠️ | Creates course work. |
| [`delete`](courses.courseWork/delete.md) | ⚠️ | Deletes a course work. |
| [`get`](courses.courseWork/get.md) |  | Returns course work. |
| [`getAddOnContext`](courses.courseWork/getAddOnContext.md) |  | Gets metadata for Classroom add-ons in the context of a specific post. |
| [`list`](courses.courseWork/list.md) |  | Returns a list of course work that the requester is permitted to view. |
| [`modifyAssignees`](courses.courseWork/modifyAssignees.md) | ⚠️ | Modifies assignee mode and options of a coursework. |
| [`patch`](courses.courseWork/patch.md) | ⚠️ | Updates one or more fields of a course work. |
| [`updateRubric`](courses.courseWork/updateRubric.md) | ⚠️ | Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. |
