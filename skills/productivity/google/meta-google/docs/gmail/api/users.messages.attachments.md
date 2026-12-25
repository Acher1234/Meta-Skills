# `gws gmail users messages attachments`

Gmail API `v1` — resource `users.messages.attachments`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.messages.attachments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the specified message attachment. |

### `get`

Gets the specified message attachment.

```bash
gws gmail users messages attachments get --params '{"userId": "me", "messageId": "MESSAGE_ID", "id": "ATTACHMENT_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/messages/{messageId}/attachments/{id}`
- Returns: `MessagePartBody`
- Scopes: `https://mail.google.com/`, `gmail.addons.current.message.action`, `gmail.addons.current.message.readonly`, `gmail.messages` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `messageId` | path | string | ✓ | The ID of the message containing the attachment. |
| `id` | path | string | ✓ | The ID of the attachment. |
