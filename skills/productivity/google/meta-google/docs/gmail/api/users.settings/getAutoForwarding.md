# `gws gmail users settings getAutoForwarding`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `getAutoForwarding`

Gets the auto-forwarding setting for the specified account. For more information, see Manage email forwarding.

```bash
gws gmail users settings getAutoForwarding --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/autoForwarding`
- Returns: `AutoForwarding`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
