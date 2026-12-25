# `gws gmail users messages untrash`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `untrash`  ⚠️ write

Removes the specified message from the trash.

```bash
gws gmail users messages untrash --params '{"userId": "me", "id": "MESSAGE_ID"}'
```

- HTTP: `POST gmail/v1/users/{userId}/messages/{id}/untrash`
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the message to remove from Trash. |
