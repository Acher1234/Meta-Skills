# `gws chat users spaces spaceNotificationSetting`

Google Chat API `v1` — resource `users.spaces.spaceNotificationSetting`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.spaces.spaceNotificationSetting.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the space notification setting. |
| [`patch`](#patch) | ⚠️ | Updates the space notification setting. |

### `get`

Gets the space notification setting. For an example, see Get the caller's space notification setting. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.spacesettings`

```bash
gws chat users spaces spaceNotificationSetting get --params '{"name": "users/USER_ID/spaces/SPACE_ID/spaceNotificationSetting"}'
```

- HTTP: `GET v1/users/{usersId}/spaces/{spacesId}/spaceNotificationSetting`
- Returns: `SpaceNotificationSetting`
- Scopes: `chat.users.spacesettings`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. |

### `patch`  ⚠️ write

Updates the space notification setting. For an example, see Update the caller's space notification setting. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.spacesettings`

```bash
gws chat users spaces spaceNotificationSetting patch --params '{"name": "users/USER_ID/spaces/SPACE_ID/spaceNotificationSetting"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/spaces/{spacesId}/spaceNotificationSetting`
- Body `--json`: `SpaceNotificationSetting` — `name`, `muteSetting`, `notificationSetting`
- Returns: `SpaceNotificationSetting`
- Scopes: `chat.users.spacesettings`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. The resource name of the space notification setting. |
| `updateMask` | query | string |  | Required. Supported field paths: - `notification_setting` - `mute_setting` |
