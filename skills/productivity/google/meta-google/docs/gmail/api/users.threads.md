# `gws gmail users threads`

Gmail API `v1` — resource `users.threads`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.threads.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Immediately and permanently deletes the specified thread. |
| [`get`](#get) |  | Gets the specified thread. |
| [`list`](#list) |  | Lists the threads in the user's mailbox. |
| [`modify`](#modify) | ⚠️ | Modifies the labels applied to the thread. |
| [`trash`](#trash) | ⚠️ | Moves the specified thread to the trash. |
| [`untrash`](#untrash) | ⚠️ | Removes the specified thread from the trash. |

### `delete`  ⚠️ write

Immediately and permanently deletes the specified thread. Any messages that belong to the thread are also deleted. This operation cannot be undone. Prefer `threads.trash` instead. For more information, see Manage threads.

```bash
gws gmail users threads delete --params '{"userId": "me", "id": "THREAD_ID"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/threads/{id}`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | ID of the Thread to delete. |

### `get`

Gets the specified thread. For more information, see Manage threads.

```bash
gws gmail users threads get --params '{"userId": "me", "id": "THREAD_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/threads/{id}`
- Returns: `Thread`
- Scopes: `https://mail.google.com/`, `gmail.addons.current.message.action`, `gmail.addons.current.message.metadata`, `gmail.addons.current.message.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the thread to retrieve. |
| `format` | query | string |  | The format to return the messages in. One of: `full`, `metadata`, `minimal`. Default `full`. |
| `metadataHeaders` | query | string[] |  | When given and format is METADATA, only include headers specified. |

### `list`

Lists the threads in the user's mailbox. For more information, see Manage threads.

```bash
gws gmail users threads list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/threads`
- Returns: `ListThreadsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.readonly`, `gmail.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `includeSpamTrash` | query | boolean |  | Include threads from `SPAM` and `TRASH` in the results. Default `false`. |
| `labelIds` | query | string[] |  | Only return threads with labels that match all of the specified label IDs. |
| `maxResults` | query | integer |  | Maximum number of threads to return. Default `100`. |
| `pageToken` | query | string |  | Page token to retrieve a specific page of results in the list. |
| `q` | query | string |  | Only return threads matching the specified query. |

### `modify`  ⚠️ write

Modifies the labels applied to the thread. This applies to all messages in the thread. For more information, see Manage threads.

```bash
gws gmail users threads modify --params '{"userId": "me", "id": "THREAD_ID"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/threads/{id}/modify`
- Body `--json`: `ModifyThreadRequest` — `removeLabelIds`, `addLabelIds`
- Returns: `Thread`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.messages.modify` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the thread to modify. |

### `trash`  ⚠️ write

Moves the specified thread to the trash. Any messages that belong to the thread are also moved to the trash. For more information, see Manage threads.

```bash
gws gmail users threads trash --params '{"userId": "me", "id": "THREAD_ID"}'
```

- HTTP: `POST gmail/v1/users/{userId}/threads/{id}/trash`
- Returns: `Thread`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the thread to Trash. |

### `untrash`  ⚠️ write

Removes the specified thread from the trash. Any messages that belong to the thread are also removed from the trash. For more information, see Manage threads.

```bash
gws gmail users threads untrash --params '{"userId": "me", "id": "THREAD_ID"}'
```

- HTTP: `POST gmail/v1/users/{userId}/threads/{id}/untrash`
- Returns: `Thread`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the thread to remove from Trash. |
