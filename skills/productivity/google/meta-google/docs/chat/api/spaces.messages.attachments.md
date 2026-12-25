# `gws chat spaces messages attachments`

Google Chat API `v1` — resource `spaces.messages.attachments`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.spaces.messages.attachments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the metadata of a message attachment. |

### `get`

Gets the metadata of a message attachment. The attachment data is fetched using the media API. For an example, see Get metadata about a message attachment. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces messages attachments get --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID/attachments/ATTACHMENT_ID"}'
```

- Output: `{"name":"…","driveDataRef":{"driveFileId":"…"},"downloadUri":"…","contentName":"…","source":"DRIVE_FILE"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the attachment, in the form `spaces/{space}/messages/{message}/attachments/{attachment}`. |
