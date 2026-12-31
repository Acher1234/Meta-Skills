# `gws gmail users messages insert`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `insert`  ⚠️ write

Directly inserts a message into only this user's mailbox similar to `IMAP APPEND`, bypassing most scanning and classification. Does not send a message. For more information, see Create and send email messages.

```bash
gws gmail users messages insert --params '{"userId": "me"}' --json '{"raw":"…","labelIds":["…"],"payload":{"mimeType":"…","filename":"…"},"snippet":"…"}' [--upload FILE]
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `deleted` | boolean |  | Mark the email as permanently deleted (not TRASH) and only visible in Google Vault to a Vault administrator. Default `false`. |
| `internalDateSource` | string |  | Source for Gmail's internal date of the message. One of: `receivedTime`, `dateHeader`. Default `receivedTime`. |
