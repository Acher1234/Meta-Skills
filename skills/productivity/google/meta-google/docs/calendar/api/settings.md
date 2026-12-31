# `gws calendar settings`

Google Calendar API `v3` — resource `settings`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema calendar.settings.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns a single user setting. |
| [`list`](#list) |  | Returns all user settings for the authenticated user. |
| [`watch`](#watch) | ⚠️ | Watch for changes to Settings resources. |

### `get`

Returns a single user setting.

```bash
gws calendar settings get --params '{"setting": "SETTING"}'
```

- Output: `{"id":"…","value":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `setting` | string | ✓ | The id of the user setting. |

### `list`

Returns all user settings for the authenticated user.

```bash
gws calendar settings list
```

- Output: `{"items":[{"id":"…","value":"…"}],"nextPageToken":"…","nextSyncToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `maxResults` | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |

### `watch`  ⚠️ write

Watch for changes to Settings resources.

```bash
gws calendar settings watch --json '{"type":"…","address":"…","resourceUri":"…","token":"…","expiration":"1"}'
```

- Output: `{"id":"…","type":"…","address":"…","resourceId":"…","resourceUri":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `maxResults` | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
