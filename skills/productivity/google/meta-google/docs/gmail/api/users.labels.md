# `gws gmail users labels`

Gmail API `v1` — resource `users.labels`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.labels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a label. For more information, see Manage labels. |
| [`delete`](#delete) | ⚠️ | Immediately and permanently deletes the specified label and removes it from any messages and threads that it's applied… |
| [`get`](#get) |  | Gets the specified label. For more information, see Manage labels. |
| [`list`](#list) |  | Lists all labels in the user's mailbox. |
| [`patch`](#patch) | ⚠️ | Patch the specified label. |
| [`update`](#update) | ⚠️ | Updates the specified label. |

### `create`  ⚠️ write

Creates a label. For more information, see Manage labels.

```bash
gws gmail users labels create --params '{"userId": "me"}' --json '{"name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1,"messagesUnread":1}'
```

- Output: `{"id":"…","name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Immediately and permanently deletes the specified label and removes it from any messages and threads that it's applied to. For more information, see Manage labels.

```bash
gws gmail users labels delete --params '{"userId": "me", "id": "LABEL_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the label to delete. |

### `get`

Gets the specified label. For more information, see Manage labels.

```bash
gws gmail users labels get --params '{"userId": "me", "id": "LABEL_ID"}'
```

- Output: `{"id":"…","name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the label to retrieve. |

### `list`

Lists all labels in the user's mailbox. For more information, see Manage labels.

```bash
gws gmail users labels list --params '{"userId": "me"}'
```

- Output: `{"labels":[{"id":"…","name":"…","type":"system"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `patch`  ⚠️ write

Patch the specified label. For more information, see Manage labels.

```bash
gws gmail users labels patch --params '{"userId": "me", "id": "LABEL_ID"}' --json '{"name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1,"messagesUnread":1}'
```

- Output: `{"id":"…","name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the label to update. |

### `update`  ⚠️ write

Updates the specified label. For more information, see Manage labels.

```bash
gws gmail users labels update --params '{"userId": "me", "id": "LABEL_ID"}' --json '{"name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1,"messagesUnread":1}'
```

- Output: `{"id":"…","name":"…","type":"system","color":{"textColor":"…","backgroundColor":"…"},"messagesTotal":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the label to update. |
