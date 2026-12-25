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

Returns availability information for a human user in Google Chat.

```bash
gws chat users availability get --params '{"name": "users/USER_ID/availability"}'
```

- HTTP: `GET v1/users/{usersId}/availability`
- Returns: `Availability`
- Scopes: `chat.users.availability`, `chat.users.availability.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to retrieve. Format: users/{user}/availability `{user}` is the id for the Person in the People API or Admin SDK directory API. For example, `users/123456789`. The user's e… |

### `markAsActive`  ⚠️ write

Marks user as `ACTIVE` in Google Chat.

```bash
gws chat users availability markAsActive --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/availability:markAsActive`
- Body `--json`: `MarkAsActiveRequest` — `expireTime`, `ttl`
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as active. Format: users/{user}/availability `{user}` is the id for the Person in the People API or Admin SDK directory API. For example, `users/123456789`. The us… |

### `markAsAway`  ⚠️ write

Marks user as `AWAY` in Google Chat.

```bash
gws chat users availability markAsAway --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/availability:markAsAway`
- Body `--json`: `MarkAsAwayRequest` — 
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as away. Format: users/{user}/availability `{user}` is the id for the Person in the People API or Admin SDK directory API. For example, `users/123456789`. The user… |

### `markAsDoNotDisturb`  ⚠️ write

Marks user as `DO_NOT_DISTURB` in Google Chat.

```bash
gws chat users availability markAsDoNotDisturb --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/availability:markAsDoNotDisturb`
- Body `--json`: `MarkAsDoNotDisturbRequest` — `expireTime`, `ttl`
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as Do Not Disturb. Format: users/{user}/availability `{user}` is the id for the Person in the People API or Admin SDK directory API. For example, `users/123456789`… |

### `patch`  ⚠️ write

Updates availability information for a human user.

```bash
gws chat users availability patch --params '{"name": "users/USER_ID/availability"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/availability`
- Body `--json`: `Availability` — `doNotDisturbMetadata`, `state`, `customStatus`, `name`
- Returns: `Availability`
- Scopes: `chat.users.availability`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the user's availability. Format: `users/{user}/availability` `{user}` is the id for the Person in the People API or Admin SDK directory API. For example, `users/123456789`. The user's email… |
| `updateMask` | query | string |  | Required. The list of fields to update. The only field that can be updated is `custom_status`. |
