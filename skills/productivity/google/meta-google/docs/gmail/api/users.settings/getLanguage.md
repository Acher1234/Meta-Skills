# `gws gmail users settings getLanguage`

Gmail API `v1`. Resource index: [users.settings](../users.settings.md) · syntax and flags: [shared](../../../shared.md).

### `getLanguage`

Gets language settings. For more information, see Manage language settings.

```bash
gws gmail users settings getLanguage --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/language`
- Returns: `LanguageSettings`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
