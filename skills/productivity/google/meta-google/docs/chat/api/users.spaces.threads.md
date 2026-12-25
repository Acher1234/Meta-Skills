# `gws chat users spaces threads`

Google Chat API `v1` — resource `users.spaces.threads`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.users.spaces.threads.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getThreadReadState`](#getthreadreadstate) |  | Returns details about a user's read state within a thread, used to identify read and unread messages. |
| [`updateThreadReadState`](#updatethreadreadstate) | ⚠️ | Updates a user's read state within a thread, used to identify read and unread messages. |

### `getThreadReadState`

Returns details about a user's read state within a thread, used to identify read and unread messages. For an example, see Get details about a user's thread read state. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.users.readstate.readonly` - `https://www.googleapis.com/auth/chat.users.readstate`

```bash
gws chat users spaces threads getThreadReadState --params '{"name": "users/USER_ID/spaces/SPACE_ID/threads/THREAD_ID/threadReadState"}'
```

- Output: `{"name":"…","lastReadTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the thread read state to retrieve. |

### `updateThreadReadState`  ⚠️ write

Updates a user's read state within a thread, used to identify read and unread messages. For an example, see Update a user's thread read state. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.readstate`

```bash
gws chat users spaces threads updateThreadReadState --params '{"name": "users/USER_ID/spaces/SPACE_ID/threads/THREAD_ID/threadReadState"}' --json '{"name":"…","lastReadTime":"2026-01-01T09:00:00Z"}'
```

- Output: `{"name":"…","lastReadTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Resource name of the thread read state. |
| `updateMask` | string |  | Required. The field paths to update. |
