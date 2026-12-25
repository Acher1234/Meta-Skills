# `gws gmail users settings updateLanguage`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `updateLanguage`  ⚠️ write

Updates language settings. For more information, see Manage language settings. If successful, the return object contains the `displayLanguage` that was saved for the user, which may differ from the value passed into the request.

```bash
gws gmail users settings updateLanguage --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `PUT gmail/v1/users/{userId}/settings/language`
- Body `--json`: `LanguageSettings` — `displayLanguage`
- Returns: `LanguageSettings`
- Scopes: `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
