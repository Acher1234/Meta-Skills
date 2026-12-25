# `gws chat users availability`

Google Chat API `v1` — resource `users.availability`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.availability.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns availability information for a human user in Google Chat. |
| [`markAsActive`](#markasactive) | ⚠️ | Marks user as `ACTIVE` in Google Chat. |
| [`markAsAway`](#markasaway) | ⚠️ | Marks user as `AWAY` in Google Chat. |
| [`markAsDoNotDisturb`](#markasdonotdisturb) | ⚠️ | Marks user as `DO_NOT_DISTURB` in Google Chat. |
| [`patch`](#patch) | ⚠️ | Updates availability information for a human user. |

### `get`

Returns availability information for a human user in Google Chat. For example, this can be used to check if a user is online or away, or to retrieve their custom status message. This method only retrieves the authenticated user's availability.

```bash
gws chat users availability get --params '{"name": "users/USER_ID/availability"}'
```

- HTTP: `GET v1/users/{usersId}/availability`
- Returns: `Availability`
- Scopes: `chat.users.availability`, `chat.users.availability.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to retrieve. |

### `markAsActive`  ⚠️ write

Marks user as `ACTIVE` in Google Chat. Sets the user's availability state to `ACTIVE`. The `ACTIVE` state lasts until the specified expiration, at which point the user's state becomes `AWAY`. Note that if the user is actively using Chat, the `ACTIVE` state duration may extend beyond the provided expiration. This method only updates the authenticated user's availability.

```bash
gws chat users availability markAsActive --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/availability:markAsActive`
- Body `--json`: `MarkAsActiveRequest` — `expireTime`, `ttl`
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as active. |

### `markAsAway`  ⚠️ write

Marks user as `AWAY` in Google Chat. Sets the user's state to away and is not affected by the user's activity. This method only updates the authenticated user's availability. Requires user authentication with authorization scope: - `https://www.googleapis.com/auth/chat.users.availability`

```bash
gws chat users availability markAsAway --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/availability:markAsAway`
- Body `--json`: `MarkAsAwayRequest` — 
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as away. |

### `markAsDoNotDisturb`  ⚠️ write

Marks user as `DO_NOT_DISTURB` in Google Chat. Sets a user's availability state to `DO_NOT_DISTURB` until a specified expiration time. When in `DO_NOT_DISTURB`, users typically won't receive notifications. This method only updates the authenticated user's availability. Requires user authentication with authorization scope: - `https://www.googleapis.com/auth/chat.users.availability`

```bash
gws chat users availability markAsDoNotDisturb --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/availability:markAsDoNotDisturb`
- Body `--json`: `MarkAsDoNotDisturbRequest` — `ttl`, `expireTime`
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as Do Not Disturb. |

### `patch`  ⚠️ write

Updates availability information for a human user. Only the `custom_status` field can be updated through this method. This method only updates the authenticated user's availability. Requires user authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.users.availability`

```bash
gws chat users availability patch --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/availability`
- Body `--json`: `Availability` — `state`, `doNotDisturbMetadata`, `customStatus`, `name`
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the user's availability. |
| `updateMask` | query | string |  | Required. The list of fields to update. |
