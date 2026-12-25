# `gws gmail users settings updatePop`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `updatePop`  ⚠️ write

Updates POP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings updatePop --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `PUT gmail/v1/users/{userId}/settings/pop`
- Body `--json`: `PopSettings` — `disposition`, `accessWindow`
- Returns: `PopSettings`
- Scopes: `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
