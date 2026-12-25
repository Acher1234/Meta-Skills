# `gws classroom courses courseWork`

Google Classroom API `v1` — resource `courses.courseWork`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.courseWork.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`create`](courses.courseWork/create.md) | ⚠️ | Creates course work. The resulting course work (and corresponding student submissions) are associated with the Develope… |
| [`delete`](courses.courseWork/delete.md) | ⚠️ | Deletes a course work. This request must be made by the Developer Console project of the OAuth client ID used to create… |
| [`get`](courses.courseWork/get.md) |  | Returns course work. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not… |
| [`getAddOnContext`](courses.courseWork/getAddOnContext.md) |  | Gets metadata for Classroom add-ons in the context of a specific post. |
| [`list`](courses.courseWork/list.md) |  | Returns a list of course work that the requester is permitted to view. |
| [`modifyAssignees`](courses.courseWork/modifyAssignees.md) | ⚠️ | Modifies assignee mode and options of a coursework. |
| [`patch`](courses.courseWork/patch.md) | ⚠️ | Updates one or more fields of a course work. |
| [`updateRubric`](courses.courseWork/updateRubric.md) | ⚠️ | Updates a rubric. See google.classroom.v1.Rubric for details of which fields can be updated. Rubric update capabilities… |
