# `gws gmail users settings cse identities`

Gmail API `v1` — resource `users.settings.cse.identities`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.settings.cse.identities.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates and configures a client-side encryption identity that's authorized to send mail from the user account. |
| [`delete`](#delete) | ⚠️ | Deletes a client-side encryption identity. |
| [`get`](#get) |  | Retrieves a client-side encryption identity configuration. |
| [`list`](#list) |  | Lists the client-side encrypted identities for an authenticated user. |
| [`patch`](#patch) | ⚠️ | Associates a different key pair with an existing client-side encryption identity. |

### `create`  ⚠️ write

Creates and configures a client-side encryption identity that's authorized to send mail from the user account. Google publishes the S/MIME certificate to a shared domain-wide directory so that people within a Google Workspace organization can encrypt and send mail to the identity.

```bash
gws gmail users settings cse identities create --params '{"userId": "me"}' --json '{"emailAddress":"…"}'
```

- Output: `{"emailAddress":"…","primaryKeyPairId":"…","signAndEncryptKeyPairs":{"signingKeyPairId":"…","encryptionKeyPairId":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The requester's primary email address. Default `me`. |

### `delete`  ⚠️ write

Deletes a client-side encryption identity. The authenticated user can no longer use the identity to send encrypted messages. You cannot restore the identity after you delete it. Instead, use the CreateCseIdentity method to create another identity with the same configuration.

```bash
gws gmail users settings cse identities delete --params '{"userId": "me", "cseEmailAddress": "CSE_EMAIL_ADDRESS"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The requester's primary email address. Default `me`. |
| `cseEmailAddress` | string | ✓ | The primary email address associated with the client-side encryption identity configuration that's removed. |

### `get`

Retrieves a client-side encryption identity configuration. For administrators managing identities and keypairs for users in their organization, requests require authorization with a service account that has domain-wide delegation authority to impersonate users with the `https://www.googleapis.com/auth/gmail.settings.basic` scope.

```bash
gws gmail users settings cse identities get --params '{"userId": "me", "cseEmailAddress": "CSE_EMAIL_ADDRESS"}'
```

- Output: `{"emailAddress":"…","primaryKeyPairId":"…","signAndEncryptKeyPairs":{"signingKeyPairId":"…","encryptionKeyPairId":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The requester's primary email address. Default `me`. |
| `cseEmailAddress` | string | ✓ | The primary email address associated with the client-side encryption identity configuration that's retrieved. |

### `list`

Lists the client-side encrypted identities for an authenticated user. For administrators managing identities and keypairs for users in their organization, requests require authorization with a service account that has domain-wide delegation authority to impersonate users with the `https://www.googleapis.com/auth/gmail.settings.basic` scope.

```bash
gws gmail users settings cse identities list --params '{"userId": "me"}'
```

- Output: `{"nextPageToken":"…","cseIdentities":[{"emailAddress":"…","primaryKeyPairId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The requester's primary email address. Default `me`. |
| `pageSize` | integer |  | The number of identities to return. Default `20`. |
| `pageToken` | string |  | Pagination token indicating which page of identities to return. |

### `patch`  ⚠️ write

Associates a different key pair with an existing client-side encryption identity. The updated key pair must validate against Google's S/MIME certificate profiles.

```bash
gws gmail users settings cse identities patch --params '{"userId": "me", "emailAddress": "EMAIL_ADDRESS"}' --json '{"emailAddress":"…"}'
```

- Output: `{"emailAddress":"…","primaryKeyPairId":"…","signAndEncryptKeyPairs":{"signingKeyPairId":"…","encryptionKeyPairId":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The requester's primary email address. Default `me`. |
| `emailAddress` | string | ✓ | The email address of the client-side encryption identity to update. |
