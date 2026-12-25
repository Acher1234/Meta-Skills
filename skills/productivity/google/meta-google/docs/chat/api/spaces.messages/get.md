# `gws chat spaces messages get`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns details about a message.

```bash
gws chat spaces messages get --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messages/{messagesId}`
- Returns: `Message`
- Scopes: `chat.app.messages.readonly`, `chat.bot`, `chat.messages`, `chat.messages.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the message. Format: `spaces/{space}/messages/{message}` If you've set a custom ID for your message, you can use the value from the `clientAssignedMessageId` field for `{message}`. For details… |
| `markupSyntax` | query | string |  | Optional. Specifies the desired output syntax for the Chat message `formatted_text` field. One of: `MARKUP_SYNTAX_UNSPECIFIED`, `MARKUP_SYNTAX_CHAT`, `MARKUP_SYNTAX_MARKDOWN`. |
