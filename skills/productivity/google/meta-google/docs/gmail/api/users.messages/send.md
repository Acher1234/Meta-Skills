# `gws gmail users messages send`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `send`  ⚠️ write

Sends the specified message to the recipients in the `To`, `Cc`, and `Bcc` headers. For more information, see Create and send email messages.

```bash
gws gmail users messages send --params '{"userId": "me"}' --json '{…}' [--upload FILE]
```

- HTTP: `POST gmail/v1/users/{userId}/messages/send`
- Body `--json`: `Message` — `sizeEstimate`, `labelIds`, `id`, `historyId`, `internalDate`, `raw`, `payload`, `threadId`, …
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.addons.current.action.compose`, `gmail.compose`, `gmail.modify` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
