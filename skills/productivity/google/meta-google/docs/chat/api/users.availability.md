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
| `name` | path | string | ✓ | Required. The resource name of the availability to retrieve. |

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
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as active. |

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
| `name` | path | string | ✓ | Required. The resource name of the availability to mark as away. |

### `markAsDoNotDisturb`  ⚠️ write

Marks user as `DO_NOT_DISTURB` in Google Chat.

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

Updates availability information for a human user.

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
