# `gws gmail users messages untrash`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `untrash`  ⚠️ write

Removes the specified message from the trash.

```bash
gws gmail users messages untrash --params '{"userId": "me", "id": "MESSAGE_ID"}'
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the message to remove from Trash. |
