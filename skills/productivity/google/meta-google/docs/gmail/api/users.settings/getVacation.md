# `gws gmail users settings getVacation`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `getVacation`

Gets vacation responder settings. For more information, see Manage vacation settings with the Gmail API.

```bash
gws gmail users settings getVacation --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/vacation`
- Returns: `VacationSettings`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
