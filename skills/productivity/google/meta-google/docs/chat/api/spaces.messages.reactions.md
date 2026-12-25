# `gws chat spaces messages reactions`

Google Chat API `v1` — resource `spaces.messages.reactions`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.messages.reactions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a reaction and adds it to a message. |
| [`delete`](#delete) | ⚠️ | Deletes a reaction to a message. |
| [`list`](#list) |  | Lists reactions to a message. |

### `create`  ⚠️ write

Creates a reaction and adds it to a message. For an example, see Add a reaction to a message. Supports the following types of authentication: - App authentication in Developer Preview with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`.

```bash
gws chat spaces messages reactions create --params '{"parent": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/messages/{messagesId}/reactions`
- Body `--json`: `Reaction` — `user`, `name`, `emoji`
- Returns: `Reaction`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`, `chat.messages.reactions` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The message where the reaction is created. |

### `delete`  ⚠️ write

Deletes a reaction to a message. For an example, see Delete a reaction. Supports the following types of authentication: - App authentication in Developer Preview with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`.

```bash
gws chat spaces messages reactions delete --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID/reactions/REACTION_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}/messages/{messagesId}/reactions/{reactionsId}`
- Returns: `Empty`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`, `chat.messages.reactions`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Name of the reaction to delete. |

### `list`

Lists reactions to a message. For an example, see List reactions for a message. Supports the following types of authentication: - App authentication in Developer Preview with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.bot`.

```bash
gws chat spaces messages reactions list --params '{"parent": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messages/{messagesId}/reactions`
- Returns: `ListReactionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.app.messages.readonly`, `chat.bot`, `chat.messages`, `chat.messages.reactions` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The message to list reactions for. |
| `filter` | query | string |  | Optional. A query filter. You can filter reactions by emoji (either `emoji.unicode` or `emoji.custom_emoji.uid`) and user (`user.name`). |
| `pageSize` | query | integer |  | Optional. The maximum number of reactions returned. |
| `pageToken` | query | string |  | Optional. (If resuming from a previous query.) A page token received from a previous list reactions call. |
