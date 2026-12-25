# `gws gmail users settings sendAs smimeInfo`

Gmail API `v1` — resource `users.settings.sendAs.smimeInfo`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.settings.sendAs.smimeInfo.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Deletes the specified S/MIME config for the specified send-as alias. |
| [`get`](#get) |  | Gets the specified S/MIME config for the specified send-as alias. |
| [`insert`](#insert) | ⚠️ | Insert (upload) the given S/MIME config for the specified send-as alias. |
| [`list`](#list) |  | Lists S/MIME configs for the specified send-as alias. |
| [`setDefault`](#setdefault) | ⚠️ | Sets the default S/MIME config for the specified send-as alias. |

### `delete`  ⚠️ write

Deletes the specified S/MIME config for the specified send-as alias. For more information, see Manage S/MIME certificates with the Gmail API.

```bash
gws gmail users settings sendAs smimeInfo delete --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL", "id": "SMIME_INFO_ID"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}/smimeInfo/{id}`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The email address that appears in the "From:" header for mail sent using this alias. |
| `id` | path | string | ✓ | The immutable ID for the SmimeInfo. |

### `get`

Gets the specified S/MIME config for the specified send-as alias. For more information, see Manage S/MIME certificates with the Gmail API.

```bash
gws gmail users settings sendAs smimeInfo get --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL", "id": "SMIME_INFO_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}/smimeInfo/{id}`
- Returns: `SmimeInfo`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The email address that appears in the "From:" header for mail sent using this alias. |
| `id` | path | string | ✓ | The immutable ID for the SmimeInfo. |

### `insert`  ⚠️ write

Insert (upload) the given S/MIME config for the specified send-as alias. Note that `pkcs12` format is required for the key. For more information, see Manage S/MIME certificates with the Gmail API.

```bash
gws gmail users settings sendAs smimeInfo insert --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}/smimeInfo`
- Body `--json`: `SmimeInfo` — `pkcs12`, `issuerCn`, `encryptedKeyPassword`, `id`, `expiration`, `isDefault`, `pem`
- Returns: `SmimeInfo`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The email address that appears in the "From:" header for mail sent using this alias. |

### `list`

Lists S/MIME configs for the specified send-as alias. For more information, see Manage S/MIME certificates with the Gmail API.

```bash
gws gmail users settings sendAs smimeInfo list --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}/smimeInfo`
- Returns: `ListSmimeInfoResponse`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The email address that appears in the "From:" header for mail sent using this alias. |

### `setDefault`  ⚠️ write

Sets the default S/MIME config for the specified send-as alias. For more information, see Manage S/MIME certificates with the Gmail API.

```bash
gws gmail users settings sendAs smimeInfo setDefault --params '{"userId": "me", "sendAsEmail": "SEND_AS_EMAIL", "id": "SMIME_INFO_ID"}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/sendAs/{sendAsEmail}/smimeInfo/{id}/setDefault`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `sendAsEmail` | path | string | ✓ | The email address that appears in the "From:" header for mail sent using this alias. |
| `id` | path | string | ✓ | The immutable ID for the SmimeInfo. |
