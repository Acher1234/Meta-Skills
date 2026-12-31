# `gws chat spaces messagePins`

Google Chat API `v1` — resource `spaces.messagePins`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.spaces.messagePins.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a message pin. |
| [`delete`](#delete) | ⚠️ | Deletes a message pin. |
| [`list`](#list) |  | Lists message pins in a space. |

### `create`  ⚠️ write

Creates a message pin. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.spaces.pins` - `https://www.googleapis.com/auth/chat.spaces`

```bash
gws chat spaces messagePins create --params '{"parent": "spaces/SPACE_ID"}' --json '{"name":"…","message":"…"}'
```

- Output: `{"name":"…","message":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The parent space in which to create the message pin. |

### `delete`  ⚠️ write

Deletes a message pin. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.spaces.pins` - `https://www.googleapis.com/auth/chat.spaces`

```bash
gws chat spaces messagePins delete --params '{"name": "spaces/SPACE_ID/messagePins/MESSAGE_PIN_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the message pin to remove. |

### `list`

Lists message pins in a space. Users can pin important messages in spaces for easy access. For more information, see Pin or unpin a conversation in Google Chat.

```bash
gws chat spaces messagePins list --params '{"parent": "spaces/SPACE_ID"}'
```

- Output: `{"nextPageToken":"…","messagePins":[{"name":"…","message":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The parent space which owns the collection of pinned items Format: `spaces/{space}` |
| `pageSize` | integer |  | Optional. The maximum number of message pins returned. |
| `pageToken` | string |  | Optional. A page token received from a previous list message pins call. |
