# `gws chat spaces`

Google Chat API `v1` — resource `spaces`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`completeImport`](spaces/completeImport.md) | ⚠️ | Completes the import process for the specified space and makes it visible to users. |
| [`create`](spaces/create.md) | ⚠️ | Creates a space. Can be used to create a named space, or a group chat in `Import mode`. For an example, see Create a sp… |
| [`delete`](spaces/delete.md) | ⚠️ | Deletes a named space. Always performs a cascading delete, which means that the space's child resources—like messages p… |
| [`findDirectMessage`](spaces/findDirectMessage.md) |  | Returns the existing direct message with the specified user. |
| [`findGroupChats`](spaces/findGroupChats.md) |  | Returns all spaces with `spaceType == GROUP_CHAT`, whose human memberships contain exactly the calling user, and the us… |
| [`get`](spaces/get.md) |  | Returns details about a space. |
| [`list`](spaces/list.md) |  | Lists spaces the caller is a member of. |
| [`patch`](spaces/patch.md) | ⚠️ | Updates a space. For an example, see Update a space. If you're updating the `displayName` field and receive the error m… |
| [`search`](spaces/search.md) |  | Returns a list of spaces in a Google Workspace organization. |
| [`setup`](spaces/setup.md) | ⚠️ | Creates a space and adds specified users to it. |
