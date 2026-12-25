# `gws chat users spaces threads`

Google Chat API `v1` — resource `users.spaces.threads`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.spaces.threads.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getThreadReadState`](#getthreadreadstate) |  | Returns details about a user's read state within a thread, used to identify read and unread messages. |
| [`updateThreadReadState`](#updatethreadreadstate) | ⚠️ | Updates a user's read state within a thread, used to identify read and unread messages. |

### `getThreadReadState`

Returns details about a user's read state within a thread, used to identify read and unread messages. For an example, see Get details about a user's thread read state. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.users.readstate.readonly` - `https://www.googleapis.com/auth/chat.users.readstate`

```bash
gws chat users spaces threads getThreadReadState --params '{"name": "users/USER_ID/spaces/SPACE_ID/threads/THREAD_ID/threadReadState"}'
```

- HTTP: `GET v1/users/{usersId}/spaces/{spacesId}/threads/{threadsId}/threadReadState`
- Returns: `ThreadReadState`
- Scopes: `chat.users.readstate`, `chat.users.readstate.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the thread read state to retrieve. |

### `updateThreadReadState`  ⚠️ write

Updates a user's read state within a thread, used to identify read and unread messages. For an example, see Update a user's thread read state. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.readstate`

```bash
gws chat users spaces threads updateThreadReadState --params '{"name": "users/USER_ID/spaces/SPACE_ID/threads/THREAD_ID/threadReadState"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/spaces/{spacesId}/threads/{threadsId}/threadReadState`
- Body `--json`: `ThreadReadState` — `lastReadTime`, `name`
- Returns: `ThreadReadState`
- Scopes: `chat.users.readstate`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Resource name of the thread read state. |
| `updateMask` | query | string |  | Required. The field paths to update. |
