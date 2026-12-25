# `gws gmail users messages trash`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `trash`  ⚠️ write

Moves the specified message to the trash.

```bash
gws gmail users messages trash --params '{"userId": "me", "id": "MESSAGE_ID"}'
```

- HTTP: `POST gmail/v1/users/{userId}/messages/{id}/trash`
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the message to Trash. |
