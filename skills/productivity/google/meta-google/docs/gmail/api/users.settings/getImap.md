# `gws gmail users settings getImap`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `getImap`

Gets IMAP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings getImap --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/imap`
- Returns: `ImapSettings`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
