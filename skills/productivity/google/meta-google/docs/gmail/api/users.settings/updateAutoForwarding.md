# `gws gmail users settings updateAutoForwarding`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `updateAutoForwarding`  ⚠️ write

Updates the auto-forwarding setting for the specified account.

```bash
gws gmail users settings updateAutoForwarding --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `PUT gmail/v1/users/{userId}/settings/autoForwarding`
- Body `--json`: `AutoForwarding` — `emailAddress`, `enabled`, `disposition`
- Returns: `AutoForwarding`
- Scopes: `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
