# `gws chat customEmojis`

Google Chat API `v1` — resource `customEmojis`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.customEmojis.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a custom emoji. Custom emojis are only available for Google Workspace accounts, and the administrator must turn… |
| [`delete`](#delete) | ⚠️ | Deletes a custom emoji. By default, users can only delete custom emoji they created. Emoji managers assigned by the adm… |
| [`get`](#get) |  | Returns details about a custom emoji. |
| [`list`](#list) |  | Lists custom emojis visible to the authenticated user. |

### `create`  ⚠️ write

Creates a custom emoji. Custom emojis are only available for Google Workspace accounts, and the administrator must turn custom emojis on for the organization. For more information, see Learn about custom emojis in Google Chat and Manage custom emoji permissions. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.customemojis`

```bash
gws chat customEmojis create --json '{…}'
```

- HTTP: `POST v1/customEmojis`
- Body `--json`: `CustomEmoji` — `payload`, `name`, `emojiName`, `uid`, `temporaryImageUri`
- Returns: `CustomEmoji`
- Scopes: `chat.customemojis`

### `delete`  ⚠️ write

Deletes a custom emoji. By default, users can only delete custom emoji they created. Emoji managers assigned by the administrator can delete any custom emoji in the organization. See Learn about custom emojis in Google Chat. Custom emojis are only available for Google Workspace accounts, and the administrator must turn custom emojis on for the organization. For more information, see Learn about c…

```bash
gws chat customEmojis delete --params '{"name": "customEmojis/CUSTOM_EMOJI_ID"}'
```

- HTTP: `DELETE v1/customEmojis/{customEmojisId}`
- Returns: `Empty`
- Scopes: `chat.customemojis`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the custom emoji to delete. Format: `customEmojis/{customEmoji}` You can use the emoji name as an alias for `{customEmoji}`. For example, `customEmojis/:example-emoji:` where `:example-emoji:`… |

### `get`

Returns details about a custom emoji.

```bash
gws chat customEmojis get --params '{"name": "customEmojis/CUSTOM_EMOJI_ID"}'
```

- HTTP: `GET v1/customEmojis/{customEmojisId}`
- Returns: `CustomEmoji`
- Scopes: `chat.customemojis`, `chat.customemojis.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the custom emoji. Format: `customEmojis/{customEmoji}` You can use the emoji name as an alias for `{customEmoji}`. For example, `customEmojis/:example-emoji:` where `:example-emoji:` is the em… |

### `list`

Lists custom emojis visible to the authenticated user.

```bash
gws chat customEmojis list
```

- HTTP: `GET v1/customEmojis`
- Returns: `ListCustomEmojisResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.customemojis`, `chat.customemojis.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `filter` | query | string |  | Optional. A query filter. Supports filtering by creator. To filter by creator, you must specify a valid value. Currently only `creator("users/me")` and `NOT creator("users/me")` are accepted to filter custom emojis by w… |
| `pageSize` | query | integer |  | Optional. The maximum number of custom emojis returned. The service can return fewer custom emojis than this value. If unspecified, the default value is 25. The maximum value is 200; values above 200 are changed to 200. |
| `pageToken` | query | string |  | Optional. (If resuming from a previous query.) A page token received from a previous list custom emoji call. Provide this to retrieve the subsequent page. When paginating, the filter value should match the call that pro… |
