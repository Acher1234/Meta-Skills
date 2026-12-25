# `gws chat spaces messages get`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns details about a message. For an example, see Get details about a message.

```bash
gws chat spaces messages get --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- Output: `{"name":"…","text":"…","attachment":[{"name":"…","downloadUri":"…","contentName":"…"}],"threadReply":true,"cards":[{"name":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the message. |
| `markupSyntax` | string |  | Optional. Specifies the desired output syntax for the Chat message `formatted_text` field. One of: `MARKUP_SYNTAX_UNSPECIFIED`, `MARKUP_SYNTAX_CHAT`, `MARKUP_SYNTAX_MARKDOWN`. |
