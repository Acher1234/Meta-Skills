# `gws chat spaces messages reactions`

Google Chat API `v1` — resource `spaces.messages.reactions`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.messages.reactions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a reaction and adds it to a message. |
| [`delete`](#delete) | ⚠️ | Deletes a reaction to a message. |
| [`list`](#list) |  | Lists reactions to a message. |

### `create`  ⚠️ write

Creates a reaction and adds it to a message.

```bash
gws chat spaces messages reactions create --params '{"parent": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/messages/{messagesId}/reactions`
- Body `--json`: `Reaction` — `emoji`, `name`, `user`
- Returns: `Reaction`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`, `chat.messages.reactions` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The message where the reaction is created. Format: `spaces/{space}/messages/{message}` |

### `delete`  ⚠️ write

Deletes a reaction to a message.

```bash
gws chat spaces messages reactions delete --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID/reactions/REACTION_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}/messages/{messagesId}/reactions/{reactionsId}`
- Returns: `Empty`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`, `chat.messages.reactions`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Name of the reaction to delete. Format: `spaces/{space}/messages/{message}/reactions/{reaction}` |

### `list`

Lists reactions to a message.

```bash
gws chat spaces messages reactions list --params '{"parent": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messages/{messagesId}/reactions`
- Returns: `ListReactionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.app.messages.readonly`, `chat.bot`, `chat.messages`, `chat.messages.reactions` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The message to list reactions for. Format: `spaces/{space}/messages/{message}` |
| `filter` | query | string |  | Optional. A query filter. You can filter reactions by emoji (either `emoji.unicode` or `emoji.custom_emoji.uid`) and user (`user.name`). To filter reactions for multiple emojis or users, join similar fields with the `OR… |
| `pageSize` | query | integer |  | Optional. The maximum number of reactions returned. The service can return fewer reactions than this value. If unspecified, the default value is 25. The maximum value is 200; values above 200 are changed to 200. |
| `pageToken` | query | string |  | Optional. (If resuming from a previous query.) A page token received from a previous list reactions call. Provide this to retrieve the subsequent page. When paginating, the filter value should match the call that provid… |
