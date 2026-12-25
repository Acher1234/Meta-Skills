# `gws chat spaces messages delete`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a message. For an example, see Delete a message.

```bash
gws chat spaces messages delete --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}/messages/{messagesId}`
- Returns: `Empty`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the message. |
| `force` | query | boolean |  | Optional. When `true`, deleting a message also deletes its threaded replies. |
