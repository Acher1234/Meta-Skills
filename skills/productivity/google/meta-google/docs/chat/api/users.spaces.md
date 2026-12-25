# `gws chat users spaces`

Google Chat API `v1` — resource `users.spaces`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.users.spaces.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getSpaceReadState`](#getspacereadstate) |  | Returns details about a user's read state within a space, used to identify read and unread messages. |
| [`updateSpaceReadState`](#updatespacereadstate) | ⚠️ | Updates a user's read state within a space, used to identify read and unread messages. |

### `getSpaceReadState`

Returns details about a user's read state within a space, used to identify read and unread messages. For an example, see Get details about a user's space read state. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.users.readstate.readonly` - `https://www.googleapis.com/auth/chat.users.readstate`

```bash
gws chat users spaces getSpaceReadState --params '{"name": "users/USER_ID/spaces/SPACE_ID/spaceReadState"}'
```

- Output: `{"name":"…","lastReadTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the space read state to retrieve. |

### `updateSpaceReadState`  ⚠️ write

Updates a user's read state within a space, used to identify read and unread messages. For an example, see Update a user's space read state. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.readstate`

```bash
gws chat users spaces updateSpaceReadState --params '{"name": "users/USER_ID/spaces/SPACE_ID/spaceReadState"}' --json '{"name":"…","lastReadTime":"2026-01-01T09:00:00Z"}'
```

- Output: `{"name":"…","lastReadTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Resource name of the space read state. |
| `updateMask` | string |  | Required. The field paths to update. |
