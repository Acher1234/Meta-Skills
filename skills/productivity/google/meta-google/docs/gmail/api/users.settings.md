# `gws gmail users settings`

Gmail API `v1` — resource `users.settings`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.settings.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getAutoForwarding`](#getautoforwarding) |  | Gets the auto-forwarding setting for the specified account. |
| [`getImap`](#getimap) |  | Gets IMAP settings. For more information, see Configure POP and IMAP settings with the Gmail API. |
| [`getLanguage`](#getlanguage) |  | Gets language settings. For more information, see Manage language settings. |
| [`getPop`](#getpop) |  | Gets POP settings. For more information, see Configure POP and IMAP settings with the Gmail API. |
| [`getVacation`](#getvacation) |  | Gets vacation responder settings. |
| [`updateAutoForwarding`](#updateautoforwarding) | ⚠️ | Updates the auto-forwarding setting for the specified account. |
| [`updateImap`](#updateimap) | ⚠️ | Updates IMAP settings. For more information, see Configure POP and IMAP settings with the Gmail API. |
| [`updateLanguage`](#updatelanguage) | ⚠️ | Updates language settings. |
| [`updatePop`](#updatepop) | ⚠️ | Updates POP settings. For more information, see Configure POP and IMAP settings with the Gmail API. |
| [`updateVacation`](#updatevacation) | ⚠️ | Updates vacation responder settings. |

### `getAutoForwarding`

Gets the auto-forwarding setting for the specified account. For more information, see Manage email forwarding.

```bash
gws gmail users settings getAutoForwarding --params '{"userId": "me"}'
```

- Output: `{"emailAddress":"…","disposition":"dispositionUnspecified","enabled":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `getImap`

Gets IMAP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings getImap --params '{"userId": "me"}'
```

- Output: `{"maxFolderSize":1,"enabled":true,"autoExpunge":true,"expungeBehavior":"expungeBehaviorUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `getLanguage`

Gets language settings. For more information, see Manage language settings.

```bash
gws gmail users settings getLanguage --params '{"userId": "me"}'
```

- Output: `{"displayLanguage":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `getPop`

Gets POP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings getPop --params '{"userId": "me"}'
```

- Output: `{"accessWindow":"accessWindowUnspecified","disposition":"dispositionUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `getVacation`

Gets vacation responder settings. For more information, see Manage vacation settings with the Gmail API.

```bash
gws gmail users settings getVacation --params '{"userId": "me"}'
```

- Output: `{"endTime":"1","responseBodyPlainText":"…","responseSubject":"…","startTime":"1","restrictToContacts":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `updateAutoForwarding`  ⚠️ write

Updates the auto-forwarding setting for the specified account. A verified forwarding address must be specified when auto-forwarding is enabled. For more information, see Manage email forwarding. This method is only available to service account clients that have been delegated domain-wide authority.

```bash
gws gmail users settings updateAutoForwarding --params '{"userId": "me"}' --json '{"emailAddress":"…","disposition":"dispositionUnspecified","enabled":true}'
```

- Output: `{"emailAddress":"…","disposition":"dispositionUnspecified","enabled":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `updateImap`  ⚠️ write

Updates IMAP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings updateImap --params '{"userId": "me"}' --json '{"maxFolderSize":1,"enabled":true,"autoExpunge":true,"expungeBehavior":"expungeBehaviorUnspecified"}'
```

- Output: `{"maxFolderSize":1,"enabled":true,"autoExpunge":true,"expungeBehavior":"expungeBehaviorUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `updateLanguage`  ⚠️ write

Updates language settings. For more information, see Manage language settings. If successful, the return object contains the `displayLanguage` that was saved for the user, which may differ from the value passed into the request.

```bash
gws gmail users settings updateLanguage --params '{"userId": "me"}' --json '{"displayLanguage":"…"}'
```

- Output: `{"displayLanguage":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `updatePop`  ⚠️ write

Updates POP settings. For more information, see Configure POP and IMAP settings with the Gmail API.

```bash
gws gmail users settings updatePop --params '{"userId": "me"}' --json '{"accessWindow":"accessWindowUnspecified","disposition":"dispositionUnspecified"}'
```

- Output: `{"accessWindow":"accessWindowUnspecified","disposition":"dispositionUnspecified"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `updateVacation`  ⚠️ write

Updates vacation responder settings. For more information, see Manage vacation settings with the Gmail API.

```bash
gws gmail users settings updateVacation --params '{"userId": "me"}' --json '{"endTime":"1","responseBodyPlainText":"…","responseSubject":"…","startTime":"1","restrictToContacts":true}'
```

- Output: `{"endTime":"1","responseBodyPlainText":"…","responseSubject":"…","startTime":"1","restrictToContacts":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
