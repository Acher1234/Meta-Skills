# `gws gmail users settings filters`

Gmail API `v1` — resource `users.settings.filters`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.settings.filters.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a filter. Note: you can only create a maximum of 1,000 filters. |
| [`delete`](#delete) | ⚠️ | Immediately and permanently deletes the specified filter. |
| [`get`](#get) |  | Gets a filter. For more information, see Manage Gmail filters. |
| [`list`](#list) |  | Lists the message filters of a Gmail user. |

### `create`  ⚠️ write

Creates a filter. Note: you can only create a maximum of 1,000 filters. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters create --params '{"userId": "me"}' --json '{"criteria":{"query":"…","excludeChats":true,"size":1},"action":{"addLabelIds":["…"],"removeLabelIds":["…"],"forward":"…"}}'
```

- Output: `{"id":"…","criteria":{"query":"…","excludeChats":true,"size":1},"action":{"addLabelIds":["…"],"removeLabelIds":["…"],"forward":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Immediately and permanently deletes the specified filter. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters delete --params '{"userId": "me", "id": "FILTER_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the filter to be deleted. |

### `get`

Gets a filter. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters get --params '{"userId": "me", "id": "FILTER_ID"}'
```

- Output: `{"id":"…","criteria":{"query":"…","excludeChats":true,"size":1},"action":{"addLabelIds":["…"],"removeLabelIds":["…"],"forward":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the filter to be fetched. |

### `list`

Lists the message filters of a Gmail user. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters list --params '{"userId": "me"}'
```

- Output: `{"filter":[{"id":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
