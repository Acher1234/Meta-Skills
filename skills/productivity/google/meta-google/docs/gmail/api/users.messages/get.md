# `gws gmail users messages get`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets the specified message.

```bash
gws gmail users messages get --params '{"userId": "me", "id": "MESSAGE_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/messages/{id}`
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.addons.current.message.action`, `gmail.addons.current.message.metadata`, `gmail.addons.current.message.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the message to retrieve. |
| `format` | query | string |  | The format to return the message in. One of: `minimal`, `full`, `raw`, `metadata`. Default `full`. |
| `metadataHeaders` | query | string[] |  | When given and format is `METADATA`, only include headers specified. |
