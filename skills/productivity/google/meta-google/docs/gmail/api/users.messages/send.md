# `gws gmail users messages send`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `send`  ⚠️ write

Sends the specified message to the recipients in the `To`, `Cc`, and `Bcc` headers. For more information, see Create and send email messages.

```bash
gws gmail users messages send --params '{"userId": "me"}' --json '{"raw":"…","labelIds":["…"],"payload":{"mimeType":"…","filename":"…"},"snippet":"…"}' [--upload FILE]
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
