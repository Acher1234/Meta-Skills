# `gws gmail users settings updateImap`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `updateImap`  ⚠️ write

Updates IMAP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings updateImap --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `PUT gmail/v1/users/{userId}/settings/imap`
- Body `--json`: `ImapSettings` — `maxFolderSize`, `enabled`, `autoExpunge`, `expungeBehavior`
- Returns: `ImapSettings`
- Scopes: `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
