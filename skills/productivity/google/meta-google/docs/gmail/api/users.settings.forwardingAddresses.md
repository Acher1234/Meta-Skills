# `gws gmail users settings forwardingAddresses`

Gmail API `v1` — resource `users.settings.forwardingAddresses`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.settings.forwardingAddresses.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a forwarding address. |
| [`delete`](#delete) | ⚠️ | Deletes the specified forwarding address and revokes any verification that may have been required. |
| [`get`](#get) |  | Gets the specified forwarding address. |
| [`list`](#list) |  | Lists the forwarding addresses for the specified account. |

### `create`  ⚠️ write

Creates a forwarding address. If ownership verification is required, a message will be sent to the recipient and the resource's verification status will be set to `pending`; otherwise, the resource will be created with verification status set to `accepted`. For more information, see Manage email forwarding.

```bash
gws gmail users settings forwardingAddresses create --params '{"userId": "me"}' --json '{"forwardingEmail":"…","verificationStatus":"verificationStatusUnspecified"}'
```

- Output: `{"forwardingEmail":"…","verificationStatus":"verificationStatusUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Deletes the specified forwarding address and revokes any verification that may have been required. For more information, see Manage email forwarding. This method is only available to service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings forwardingAddresses delete --params '{"userId": "me", "forwardingEmail": "FORWARDING_EMAIL"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `forwardingEmail` | string | ✓ | The forwarding address to be deleted. |

### `get`

Gets the specified forwarding address. For more information, see Manage email forwarding.

```bash
gws gmail users settings forwardingAddresses get --params '{"userId": "me", "forwardingEmail": "FORWARDING_EMAIL"}'
```

- Output: `{"forwardingEmail":"…","verificationStatus":"verificationStatusUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `forwardingEmail` | string | ✓ | The forwarding address to be retrieved. |

### `list`

Lists the forwarding addresses for the specified account. For more information, see Manage email forwarding.

```bash
gws gmail users settings forwardingAddresses list --params '{"userId": "me"}'
```

- Output: `{"forwardingAddresses":[{"forwardingEmail":"…","verificationStatus":"verificationStatusUnspecified"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
