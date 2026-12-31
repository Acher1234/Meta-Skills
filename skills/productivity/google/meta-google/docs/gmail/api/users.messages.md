# `gws gmail users messages`

Gmail API `v1` — resource `users.messages`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.messages.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`batchDelete`](users.messages/batchDelete.md) | ⚠️ | Deletes many messages by message ID. |
| [`batchModify`](users.messages/batchModify.md) | ⚠️ | Modifies the labels and the Classification Label values on the specified messages. |
| [`delete`](users.messages/delete.md) | ⚠️ | Immediately and permanently deletes the specified message. |
| [`get`](users.messages/get.md) |  | Gets the specified message. |
| [`import`](users.messages/import.md) | ⚠️ | Imports a message into only this user's mailbox, with standard email delivery scanning and classification similar to… |
| [`insert`](users.messages/insert.md) | ⚠️ | Directly inserts a message into only this user's mailbox similar to `IMAP APPEND`, bypassing most scanning and… |
| [`list`](users.messages/list.md) |  | Lists the messages in the user's mailbox. |
| [`modify`](users.messages/modify.md) | ⚠️ | Modifies the labels and the Classification Label values on the specified message. |
| [`send`](users.messages/send.md) | ⚠️ | Sends the specified message to the recipients in the `To`, `Cc`, and `Bcc` headers. |
| [`trash`](users.messages/trash.md) | ⚠️ | Moves the specified message to the trash. |
| [`untrash`](users.messages/untrash.md) | ⚠️ | Removes the specified message from the trash. |
