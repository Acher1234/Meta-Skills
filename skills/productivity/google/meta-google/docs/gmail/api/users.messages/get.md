# `gws gmail users messages get`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets the specified message.

```bash
gws gmail users messages get --params '{"userId": "me", "id": "MESSAGE_ID"}'
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the message to retrieve. |
| `format` | string |  | The format to return the message in. One of: `minimal`, `full`, `raw`, `metadata`. Default `full`. |
| `metadataHeaders` | string[] |  | When given and format is `METADATA`, only include headers specified. |
