# `gws chat spaces search`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `search`

Returns a list of spaces in a Google Workspace organization.

```bash
gws chat spaces search
```

- HTTP: `GET v1/spaces:search`
- Returns: `SearchSpacesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.admin.spaces`, `chat.admin.spaces.readonly`, `chat.spaces`, `chat.spaces.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `orderBy` | query | string |  | Optional. How the list of spaces is ordered. Supported attributes to order by are: - `membership_count.joined_direct_human_user_count` — Denotes the count of human users that have directly joined a space. - `last_active… |
| `pageSize` | query | integer |  | The maximum number of spaces to return. |
| `pageToken` | query | string |  | A token, received from the previous search spaces call. |
| `query` | query | string |  | Required. A search query. You can search by using the following parameters when `useAdminAccess` is set to `true`: - `create_time` - `customer` - `display_name` - `external_user_allowed` - `last_active_time` - `space_hi… |
| `useAdminAccess` | query | boolean |  | When `true`, the method runs using the user's Google Workspace administrator privileges. |
