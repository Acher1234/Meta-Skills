# `gws gmail users settings cse keypairs`

Gmail API `v1` — resource `users.settings.cse.keypairs`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.settings.cse.keypairs.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates and uploads a client-side encryption S/MIME public key certificate chain and private key metadata for the… |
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
- Body `--json`: `CseKeyPair` — `privateKeyMetadata`, `disableTime`, `enablementState`, `pem`, `pkcs7`, `subjectEmailAddresses`, `keyPairId`
- Returns: `CseKeyPair`
- Scopes: `gmail.settings.basic`, `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The requester's primary email address. Default `me`. |
| `chainValidation` | query | string |  | The type of certificate chain validation to perform at creation. One of: `all`, `none`. Default `all`. |

### `disable`  ⚠️ write

Turns off a client-side encryption key pair. The authenticated user can no longer use the key pair to decrypt incoming CSE message texts or sign outgoing CSE mail. To regain access, use the EnableCseKeyPair to turn on the key pair. After 30 days, you can permanently delete the key pair by using the ObliterateCseKeyPair method.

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

Turns on a client-side encryption key pair that was turned off. The key pair becomes active again for any associated client-side encryption identities.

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

Retrieves an existing client-side encryption key pair. For administrators managing identities and keypairs for users in their organization, requests require authorization with a service account that has domain-wide delegation authority to impersonate users with the `https://www.googleapis.com/auth/gmail.settings.basic` scope.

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

Lists client-side encryption key pairs for an authenticated user. For administrators managing identities and keypairs for users in their organization, requests require authorization with a service account that has domain-wide delegation authority to impersonate users with the `https://www.googleapis.com/auth/gmail.settings.basic` scope.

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

Deletes a client-side encryption key pair permanently and immediately. You can only permanently delete key pairs that have been turned off for more than 30 days. To turn off a key pair, use the DisableCseKeyPair method. Gmail can't restore or decrypt any messages that were encrypted by an obliterated key.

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
