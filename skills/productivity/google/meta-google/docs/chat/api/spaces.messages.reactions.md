# `gws chat spaces messages reactions`

Google Chat API `v1` — resource `spaces.messages.reactions`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.spaces.messages.reactions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a reaction and adds it to a message. |
| [`delete`](#delete) | ⚠️ | Deletes a reaction to a message. |
| [`list`](#list) |  | Lists reactions to a message. |

### `create`  ⚠️ write

Creates a reaction and adds it to a message. For an example, see Add a reaction to a message. Supports the following types of authentication: - App authentication in Developer Preview with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`.

```bash
gws chat spaces messages reactions create --params '{"parent": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{"name":"…","emoji":{"unicode":"…"}}'
```

- Output: `{"name":"…","user":{"name":"…","displayName":"…","type":"HUMAN"},"emoji":{"unicode":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The message where the reaction is created. |

### `delete`  ⚠️ write

Deletes a reaction to a message. For an example, see Delete a reaction. Supports the following types of authentication: - App authentication in Developer Preview with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`.

```bash
gws chat spaces messages reactions delete --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID/reactions/REACTION_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Name of the reaction to delete. |

### `list`

Lists reactions to a message. For an example, see List reactions for a message. Supports the following types of authentication: - App authentication in Developer Preview with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.bot`.

```bash
gws chat spaces messages reactions list --params '{"parent": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- Output: `{"nextPageToken":"…","reactions":[{"name":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The message to list reactions for. |
| `filter` | string |  | Optional. A query filter. You can filter reactions by emoji (either `emoji.unicode` or `emoji.custom_emoji.uid`) and user (`user.name`). |
| `pageSize` | integer |  | Optional. The maximum number of reactions returned. |
| `pageToken` | string |  | Optional. (If resuming from a previous query.) A page token received from a previous list reactions call. |
