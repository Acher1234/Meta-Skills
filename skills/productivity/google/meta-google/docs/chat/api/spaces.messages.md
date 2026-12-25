# `gws chat spaces messages`

Google Chat API `v1` — resource `spaces.messages`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.messages.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`create`](spaces.messages/create.md) | ⚠️ | Creates a message in a Google Chat space. |
| [`delete`](spaces.messages/delete.md) | ⚠️ | Deletes a message. For an example, see Delete a message. Supports the following types of authentication: - App authenti… |
| [`get`](spaces.messages/get.md) |  | Returns details about a message. |
| [`list`](spaces.messages/list.md) |  | Lists messages in a space that the caller is a member of, including messages from blocked members and spaces. |
| [`patch`](spaces.messages/patch.md) | ⚠️ | Updates a message. There's a difference between the `patch` and `update` methods. The `patch` method uses a `patch` req… |
| [`replaceCards`](spaces.messages/replaceCards.md) | ⚠️ | Replaces the cards included in a message. |
| [`search`](spaces.messages/search.md) |  | Searches for messages in Google Chat that the calling user has access to. |
| [`update`](spaces.messages/update.md) | ⚠️ | Updates a message. There's a difference between the `patch` and `update` methods. The `patch` method uses a `patch` req… |
