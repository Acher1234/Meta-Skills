# `gws gmail users settings sendAs`

Gmail API `v1` — resource `users.settings.sendAs`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.settings.sendAs.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a custom "from" send-as alias. |
| [`delete`](#delete) | ⚠️ | Deletes the specified send-as alias. |
| [`get`](#get) |  | Gets the specified send-as alias. |
| [`list`](#list) |  | Lists the send-as aliases for the specified account. |
| [`patch`](#patch) | ⚠️ | Patch the specified send-as alias. |
| [`update`](#update) | ⚠️ | Updates a send-as alias. If a signature is provided, Gmail will sanitize the HTML before saving it with the alias. For… |
| [`verify`](#verify) | ⚠️ | Sends a verification email to the specified send-as alias address. |

### `create`  ⚠️ write

Creates a custom "from" send-as alias.

```bash
gws gmail users settings sendAs create --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/sendAs`
- Body `--json`: `SendAs` — `treatAsAlias`, `isDefault`, `smtpMsa`, `verificationStatus`, `displayName`, `replyToAddress`, `signature`, `sendAsEmail`, …
- Returns: `SendAs`
- Scopes: `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Deletes the specified send-as alias.

```bash
gws gmail users settings sendAs delete --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}`
- Scopes: `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The send-as alias to be deleted. |

### `get`

Gets the specified send-as alias.

```bash
gws gmail users settings sendAs get --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}`
- Returns: `SendAs`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The send-as alias to be retrieved. |

### `list`

Lists the send-as aliases for the specified account.

```bash
gws gmail users settings sendAs list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/sendAs`
- Returns: `ListSendAsResponse`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `patch`  ⚠️ write

Patch the specified send-as alias.

```bash
gws gmail users settings sendAs patch --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}' --json '{…}'
```

- HTTP: `PATCH gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}`
- Body `--json`: `SendAs` — `treatAsAlias`, `isDefault`, `smtpMsa`, `verificationStatus`, `displayName`, `replyToAddress`, `signature`, `sendAsEmail`, …
- Returns: `SendAs`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The send-as alias to be updated. |

### `update`  ⚠️ write

Updates a send-as alias. If a signature is provided, Gmail will sanitize the HTML before saving it with the alias. For more information, see Manage aliases and signatures with the Gmail API. Addresses other than the primary address for the account can only be updated by service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings sendAs update --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}' --json '{…}'
```

- HTTP: `PUT gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}`
- Body `--json`: `SendAs` — `treatAsAlias`, `isDefault`, `smtpMsa`, `verificationStatus`, `displayName`, `replyToAddress`, `signature`, `sendAsEmail`, …
- Returns: `SendAs`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The send-as alias to be updated. |

### `verify`  ⚠️ write

Sends a verification email to the specified send-as alias address.

```bash
gws gmail users settings sendAs verify --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}/verify`
- Scopes: `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The send-as alias to be verified. |
