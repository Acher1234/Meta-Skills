# `gws gmail users messages delete`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Immediately and permanently deletes the specified message. This operation cannot be undone. Prefer `messages.trash` instead.

```bash
gws gmail users messages delete --params '{"userId": "me", "id": "MESSAGE_ID"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/messages/{id}`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the message to delete. |
