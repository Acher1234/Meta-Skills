# `gws chat customEmojis`

Google Chat API `v1` — resource `customEmojis`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.customEmojis.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a custom emoji. |
| [`delete`](#delete) | ⚠️ | Deletes a custom emoji. By default, users can only delete custom emoji they created. |
| [`get`](#get) |  | Returns details about a custom emoji. |
| [`list`](#list) |  | Lists custom emojis visible to the authenticated user. |

### `create`  ⚠️ write

Creates a custom emoji. Custom emojis are only available for Google Workspace accounts, and the administrator must turn custom emojis on for the organization. For more information, see Learn about custom emojis in Google Chat and Manage custom emoji permissions. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.customemojis`

```bash
gws chat customEmojis create --json '{"name":"…","payload":{"filename":"…","fileContent":"…"},"emojiName":"…"}'
```

- Output: `{"name":"…","payload":{"filename":"…","fileContent":"…"},"uid":"…","emojiName":"…","temporaryImageUri":"…"}`

### `delete`  ⚠️ write

Deletes a custom emoji. By default, users can only delete custom emoji they created. Emoji managers assigned by the administrator can delete any custom emoji in the organization. See Learn about custom emojis in Google Chat. Custom emojis are only available for Google Workspace accounts, and the administrator must turn custom emojis on for the organization.

```bash
gws chat customEmojis delete --params '{"name": "customEmojis/CUSTOM_EMOJI_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the custom emoji to delete. |

### `get`

Returns details about a custom emoji. Custom emojis are only available for Google Workspace accounts, and the administrator must turn custom emojis on for the organization. For more information, see Learn about custom emojis in Google Chat and Manage custom emoji permissions.

```bash
gws chat customEmojis get --params '{"name": "customEmojis/CUSTOM_EMOJI_ID"}'
```

- Output: `{"name":"…","payload":{"filename":"…","fileContent":"…"},"uid":"…","emojiName":"…","temporaryImageUri":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the custom emoji. |

### `list`

Lists custom emojis visible to the authenticated user. Custom emojis are only available for Google Workspace accounts, and the administrator must turn custom emojis on for the organization. For more information, see Learn about custom emojis in Google Chat and Manage custom emoji permissions.

```bash
gws chat customEmojis list
```

- Output: `{"nextPageToken":"…","customEmojis":[{"name":"…","uid":"…","emojiName":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `filter` | string |  | Optional. A query filter. Supports filtering by creator. |
| `pageSize` | integer |  | Optional. The maximum number of custom emojis returned. |
| `pageToken` | string |  | Optional. (If resuming from a previous query.) A page token received from a previous list custom emoji call. |
