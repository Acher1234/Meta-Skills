# `gws gmail users settings forwardingAddresses`

Gmail API `v1` — resource `users.settings.forwardingAddresses`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.settings.forwardingAddresses.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a forwarding address. |
| [`delete`](#delete) | ⚠️ | Deletes the specified forwarding address and revokes any verification that may have been required. |
| [`get`](#get) |  | Gets the specified forwarding address. |
| [`list`](#list) |  | Lists the forwarding addresses for the specified account. |

### `create`  ⚠️ write

Creates a forwarding address. If ownership verification is required, a message will be sent to the recipient and the resource's verification status will be set to `pending`; otherwise, the resource will be created with verification status set to `accepted`. For more information, see Manage email forwarding.

```bash
gws gmail users settings forwardingAddresses create --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/forwardingAddresses`
- Body `--json`: `ForwardingAddress` — `forwardingEmail`, `verificationStatus`
- Returns: `ForwardingAddress`
- Scopes: `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Deletes the specified forwarding address and revokes any verification that may have been required. For more information, see Manage email forwarding. This method is only available to service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings forwardingAddresses delete --params '{"userId": "me", "forwardingEmail": "FORWARDING_EMAIL"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/settings/forwardingAddresses/{forwardingEmail}`
- Scopes: `gmail.settings.sharing`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `forwardingEmail` | path | string | ✓ | The forwarding address to be deleted. |

### `get`

Gets the specified forwarding address. For more information, see Manage email forwarding.

```bash
gws gmail users settings forwardingAddresses get --params '{"userId": "me", "forwardingEmail": "FORWARDING_EMAIL"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/forwardingAddresses/{forwardingEmail}`
- Returns: `ForwardingAddress`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `forwardingEmail` | path | string | ✓ | The forwarding address to be retrieved. |

### `list`

Lists the forwarding addresses for the specified account. For more information, see Manage email forwarding.

```bash
gws gmail users settings forwardingAddresses list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/forwardingAddresses`
- Returns: `ListForwardingAddressesResponse`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
