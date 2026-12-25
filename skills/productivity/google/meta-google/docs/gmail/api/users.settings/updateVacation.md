# `gws gmail users settings updateVacation`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `updateVacation`  ⚠️ write

Updates vacation responder settings. For more information, see Manage vacation settings with the Gmail API.

```bash
gws gmail users settings updateVacation --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `PUT gmail/v1/users/{userId}/settings/vacation`
- Body `--json`: `VacationSettings` — `endTime`, `responseBodyPlainText`, `responseSubject`, `startTime`, `restrictToContacts`, `restrictToDomain`, `responseBodyHtml`, `enableAutoReply`
- Returns: `VacationSettings`
- Scopes: `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
