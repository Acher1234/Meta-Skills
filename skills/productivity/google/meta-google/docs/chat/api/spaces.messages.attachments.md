# `gws chat spaces messages attachments`

Google Chat API `v1` — resource `spaces.messages.attachments`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.messages.attachments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the metadata of a message attachment. |

### `get`

Gets the metadata of a message attachment. The attachment data is fetched using the media API. For an example, see Get metadata about a message attachment. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces messages attachments get --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID/attachments/ATTACHMENT_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messages/{messagesId}/attachments/{attachmentsId}`
- Returns: `Attachment`
- Scopes: `chat.bot`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the attachment, in the form `spaces/{space}/messages/{message}/attachments/{attachment}`. |
