# `gws chat spaces messages delete`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a message. For an example, see Delete a message. Supports the following types of authentication: - App authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot` - User authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.messages` - `https://www.googleapis.com/auth/chat.import` (import mode spaces only) When…

```bash
gws chat spaces messages delete --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}/messages/{messagesId}`
- Returns: `Empty`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the message. Format: `spaces/{space}/messages/{message}` If you've set a custom ID for your message, you can use the value from the `clientAssignedMessageId` field for `{message}`. For details… |
| `force` | query | boolean |  | Optional. When `true`, deleting a message also deletes its threaded replies. When `false`, if a message has threaded replies, deletion fails. Only applies when authenticating as a user. Has no effect when [authenticatin… |
