# `gws calendar settings`

Google Calendar API `v3` — resource `settings`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.settings.<method>`.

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

- HTTP: `GET users/me/settings/{setting}`
- Returns: `Setting`
- Scopes: `calendar`, `calendar.readonly`, `calendar.settings`, `calendar.settings.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `setting` | path | string | ✓ | The id of the user setting. |

### `list`

Returns all user settings for the authenticated user.

```bash
gws calendar settings list
```

- HTTP: `GET users/me/settings`
- Returns: `Settings`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.readonly`, `calendar.settings`, `calendar.settings.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `maxResults` | query | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |

### `watch`  ⚠️ write

Watch for changes to Settings resources.

```bash
gws calendar settings watch --json '{…}'
```

- HTTP: `POST users/me/settings/watch`
- Body `--json`: `Channel` — `kind`, `resourceId`, `address`, `id`, `resourceUri`, `params`, `token`, `expiration`, …
- Returns: `Channel`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.readonly`, `calendar.settings`, `calendar.settings.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `maxResults` | query | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
