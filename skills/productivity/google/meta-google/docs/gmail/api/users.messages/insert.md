# `gws gmail users messages insert`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `insert`  ⚠️ write

Directly inserts a message into only this user's mailbox similar to `IMAP APPEND`, bypassing most scanning and classification. Does not send a message. For more information, see Create and send email messages.

```bash
gws gmail users messages insert --params '{"userId": "me"}' --json '{…}' [--upload FILE]
```

- HTTP: `POST gmail/v1/users/{userId}/messages`
- Body `--json`: `Message` — `sizeEstimate`, `labelIds`, `id`, `historyId`, `internalDate`, `raw`, `payload`, `threadId`, …
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.insert`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `deleted` | query | boolean |  | Mark the email as permanently deleted (not TRASH) and only visible in Google Vault to a Vault administrator. Default `false`. |
| `internalDateSource` | query | string |  | Source for Gmail's internal date of the message. One of: `receivedTime`, `dateHeader`. Default `receivedTime`. |
