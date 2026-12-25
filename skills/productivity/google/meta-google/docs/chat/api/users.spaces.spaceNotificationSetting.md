# `gws chat users spaces spaceNotificationSetting`

Google Chat API `v1` — resource `users.spaces.spaceNotificationSetting`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.spaces.spaceNotificationSetting.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the space notification setting. |
| [`patch`](#patch) | ⚠️ | Updates the space notification setting. |

### `get`

Gets the space notification setting.

```bash
gws chat users spaces spaceNotificationSetting get --params '{"name": "users/USER_ID/spaces/SPACE_ID/spaceNotificationSetting"}'
```

- HTTP: `GET v1/users/{usersId}/spaces/{spacesId}/spaceNotificationSetting`
- Returns: `SpaceNotificationSetting`
- Scopes: `chat.users.spacesettings`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Format: users/{user}/spaces/{space}/spaceNotificationSetting - `users/me/spaces/{space}/spaceNotificationSetting`, OR - `users/user@example.com/spaces/{space}/spaceNotificationSetting`, OR - `users/123456789/s… |

### `patch`  ⚠️ write

Updates the space notification setting.

```bash
gws chat users spaces spaceNotificationSetting patch --params '{"name": "users/USER_ID/spaces/SPACE_ID/spaceNotificationSetting"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/spaces/{spacesId}/spaceNotificationSetting`
- Body `--json`: `SpaceNotificationSetting` — `name`, `muteSetting`, `notificationSetting`
- Returns: `SpaceNotificationSetting`
- Scopes: `chat.users.spacesettings`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. The resource name of the space notification setting. Format: `users/{user}/spaces/{space}/spaceNotificationSetting`. |
| `updateMask` | query | string |  | Required. Supported field paths: - `notification_setting` - `mute_setting` |
