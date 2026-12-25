# `gws drive files`

Google Drive API `v3` — resource `files`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.files.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`copy`](files/copy.md) | ⚠️ | Creates a copy of a file and applies any requested updates with patch semantics. |
| [`create`](files/create.md) | ⚠️ | Creates a file. For more information, see Create and manage files. |
| [`delete`](files/delete.md) | ⚠️ | Permanently deletes a file owned by the user without moving it to the trash. |
| [`download`](files/download.md) | ⚠️ | Downloads the content of a file. |
| [`emptyTrash`](files/emptyTrash.md) | ⚠️ | Permanently deletes all of the user's trashed files. |
| [`export`](files/export.md) |  | Exports a Google Workspace document to the requested MIME type and returns exported byte content. |
| [`generateCseToken`](files/generateCseToken.md) |  | Generates a CSE token which can be used to create or update CSE files. |
| [`generateIds`](files/generateIds.md) |  | Generates a set of file IDs which can be provided in create or copy requests. |
| [`get`](files/get.md) |  | Gets a file's metadata or content by ID. |
| [`list`](files/list.md) |  | Lists the user's files. For more information, see Search for files and folders. |
| [`listLabels`](files/listLabels.md) |  | Lists the labels on a file. |
| [`modifyLabels`](files/modifyLabels.md) | ⚠️ | Modifies the set of labels applied to a file. |
| [`update`](files/update.md) | ⚠️ | Updates a file's metadata, content, or both. |
| [`watch`](files/watch.md) | ⚠️ | Subscribes to changes to a file. |
