# `gws gmail users settings delegates`

Gmail API `v1` — resource `users.settings.delegates`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.settings.delegates.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Adds a delegate with its verification status set directly to `accepted`, without sending any verification email. |
| [`delete`](#delete) | ⚠️ | Removes the specified delegate (which can be of any verification status), and revokes any verification that may have… |
| [`get`](#get) |  | Gets the specified delegate. |
| [`list`](#list) |  | Lists the delegates for the specified account. |

### `create`  ⚠️ write

Adds a delegate with its verification status set directly to `accepted`, without sending any verification email. The delegate user must be a member of the same Google Workspace organization as the delegator user. For more information, see Manage delegates. Gmail imposes limitations on the number of delegates and delegators each user in a Google Workspace organization can have.

```bash
gws gmail users settings delegates create --params '{"userId": "me"}' --json '{"delegateEmail":"…","verificationStatus":"verificationStatusUnspecified"}'
```

- Output: `{"delegateEmail":"…","verificationStatus":"verificationStatusUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Removes the specified delegate (which can be of any verification status), and revokes any verification that may have been required for using it. For more information, see Manage delegates. A delegate user must be referred to by their primary email address, and not an email alias. This method is only available to service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings delegates delete --params '{"userId": "me", "delegateEmail": "DELEGATE_EMAIL"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `delegateEmail` | string | ✓ | The email address of the user to be removed as a delegate. |

### `get`

Gets the specified delegate. For more information, see Manage delegates. A delegate user must be referred to by their primary email address, and not an email alias. This method is only available to service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings delegates get --params '{"userId": "me", "delegateEmail": "DELEGATE_EMAIL"}'
```

- Output: `{"delegateEmail":"…","verificationStatus":"verificationStatusUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `delegateEmail` | string | ✓ | The email address of the user whose delegate relationship is to be retrieved. |

### `list`

Lists the delegates for the specified account. For more information, see Manage delegates. This method is only available to service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings delegates list --params '{"userId": "me"}'
```

- Output: `{"delegates":[{"delegateEmail":"…","verificationStatus":"verificationStatusUnspecified"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
