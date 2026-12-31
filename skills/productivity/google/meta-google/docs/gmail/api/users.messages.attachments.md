# `gws gmail users messages attachments`

Gmail API `v1` — resource `users.messages.attachments`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.messages.attachments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the specified message attachment. |

### `get`

Gets the specified message attachment.

```bash
gws gmail users messages attachments get --params '{"userId": "me", "messageId": "MESSAGE_ID", "id": "ATTACHMENT_ID"}'
```

- Output: `{"size":1,"data":"…","attachmentId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `messageId` | string | ✓ | The ID of the message containing the attachment. |
| `id` | string | ✓ | The ID of the attachment. |
