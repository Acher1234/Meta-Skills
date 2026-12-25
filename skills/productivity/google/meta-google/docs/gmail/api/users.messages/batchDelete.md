# `gws gmail users messages batchDelete`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `batchDelete`  ⚠️ write

Deletes many messages by message ID. Provides no guarantees that messages were not already deleted or even existed at all.

```bash
gws gmail users messages batchDelete --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/messages/batchDelete`
- Body `--json`: `BatchDeleteMessagesRequest` — `ids`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
