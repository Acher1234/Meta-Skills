# `gws chat spaces messagePins`

Google Chat API `v1` — resource `spaces.messagePins`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.messagePins.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a message pin. Requires user authentication with one of the following authorization scopes: - `https://www.goog… |
| [`delete`](#delete) | ⚠️ | Deletes a message pin. Requires user authentication with one of the following authorization scopes: - `https://www.goog… |
| [`list`](#list) |  | Lists message pins in a space. |

### `create`  ⚠️ write

Creates a message pin. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.spaces.pins` - `https://www.googleapis.com/auth/chat.spaces`

```bash
gws chat spaces messagePins create --params '{"parent": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/messagePins`
- Body `--json`: `MessagePin` — `name`, `message`
- Returns: `MessagePin`
- Scopes: `chat.spaces`, `chat.spaces.pins`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent space in which to create the message pin. Format: spaces/{space} |

### `delete`  ⚠️ write

Deletes a message pin. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.spaces.pins` - `https://www.googleapis.com/auth/chat.spaces`

```bash
gws chat spaces messagePins delete --params '{"name": "spaces/SPACE_ID/messagePins/MESSAGE_PIN_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}/messagePins/{messagePinsId}`
- Returns: `Empty`
- Scopes: `chat.spaces`, `chat.spaces.pins`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the message pin to remove. Format: spaces/{space}/messagePins/{message_pin} |

### `list`

Lists message pins in a space.

```bash
gws chat spaces messagePins list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messagePins`
- Returns: `ListMessagePinsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.spaces`, `chat.spaces.pins`, `chat.spaces.pins.readonly`, `chat.spaces.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent space which owns the collection of pinned items Format: `spaces/{space}` |
| `pageSize` | query | integer |  | Optional. The maximum number of message pins returned. The service might return fewer messages than this value. The maximum value is 100. If you use a value more than 100, it's automatically changed to 100. If unspecifi… |
| `pageToken` | query | string |  | Optional. A page token received from a previous list message pins call. Provide this parameter to retrieve the subsequent page. When paginating, all other parameters provided should match the call that provided the page… |
