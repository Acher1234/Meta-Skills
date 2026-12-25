# `gws gmail users settings cse keypairs`

Gmail API `v1` — resource `users.settings.cse.keypairs`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.settings.cse.keypairs.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates and uploads a client-side encryption S/MIME public key certificate chain and private key metadata for the authe… |
| [`disable`](#disable) | ⚠️ | Turns off a client-side encryption key pair. |
| [`enable`](#enable) | ⚠️ | Turns on a client-side encryption key pair that was turned off. |
| [`get`](#get) |  | Retrieves an existing client-side encryption key pair. |
| [`list`](#list) |  | Lists client-side encryption key pairs for an authenticated user. |
| [`obliterate`](#obliterate) | ⚠️ | Deletes a client-side encryption key pair permanently and immediately. |

### `create`  ⚠️ write

Creates and uploads a client-side encryption S/MIME public key certificate chain and private key metadata for the authenticated user.

```bash
gws gmail users settings cse keypairs create --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/cse/keypairs`
- Body `--json`: `CseKeyPair` — `pkcs7`, `privateKeyMetadata`, `pem`, `keyPairId`, `subjectEmailAddresses`, `enablementState`, `disableTime`
- Returns: `CseKeyPair`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `chainValidation` | query | string |  | The type of certificate chain validation to perform at creation. One of: `all`, `none`. Default `all`. |

### `disable`  ⚠️ write

Turns off a client-side encryption key pair.

```bash
gws gmail users settings cse keypairs disable --params '{"userId": "me", "keyPairId": "KEY_PAIR_ID"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/cse/keypairs/{keyPairId}:disable`
- Body `--json`: `DisableCseKeyPairRequest` — 
- Returns: `CseKeyPair`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `keyPairId` | path | string | ✓ | The identifier of the key pair to turn off. |

### `enable`  ⚠️ write

Turns on a client-side encryption key pair that was turned off.

```bash
gws gmail users settings cse keypairs enable --params '{"userId": "me", "keyPairId": "KEY_PAIR_ID"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/cse/keypairs/{keyPairId}:enable`
- Body `--json`: `EnableCseKeyPairRequest` — 
- Returns: `CseKeyPair`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `keyPairId` | path | string | ✓ | The identifier of the key pair to turn on. |

### `get`

Retrieves an existing client-side encryption key pair.

```bash
gws gmail users settings cse keypairs get --params '{"userId": "me", "keyPairId": "KEY_PAIR_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/cse/keypairs/{keyPairId}`
- Returns: `CseKeyPair`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `keyPairId` | path | string | ✓ | The identifier of the key pair to retrieve. |

### `list`

Lists client-side encryption key pairs for an authenticated user.

```bash
gws gmail users settings cse keypairs list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/cse/keypairs`
- Returns: `ListCseKeyPairsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `pageSize` | query | integer |  | The number of key pairs to return. Default `20`. |
| `pageToken` | query | string |  | Pagination token indicating which page of key pairs to return. |

### `obliterate`  ⚠️ write

Deletes a client-side encryption key pair permanently and immediately.

```bash
gws gmail users settings cse keypairs obliterate --params '{"userId": "me", "keyPairId": "KEY_PAIR_ID"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/cse/keypairs/{keyPairId}:obliterate`
- Body `--json`: `ObliterateCseKeyPairRequest` — 
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `keyPairId` | path | string | ✓ | The identifier of the key pair to obliterate. |
