# `gws classroom courses announcements`

Google Classroom API `v1` — resource `courses.announcements`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.announcements.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`create`](courses.announcements/create.md) | ⚠️ | Creates an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is… |
| [`delete`](courses.announcements/delete.md) | ⚠️ | Deletes an announcement. This request must be made by the Developer Console project of the OAuth client ID used to crea… |
| [`get`](courses.announcements/get.md) |  | Returns an announcement. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is… |
| [`getAddOnContext`](courses.announcements/getAddOnContext.md) |  | Gets metadata for Classroom add-ons in the context of a specific post. |
| [`list`](courses.announcements/list.md) |  | Returns a list of announcements that the requester is permitted to view. |
| [`modifyAssignees`](courses.announcements/modifyAssignees.md) | ⚠️ | Modifies assignee mode and options of an announcement. |
| [`patch`](courses.announcements/patch.md) | ⚠️ | Updates one or more fields of an announcement. |
