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
| `orderBy` | query | string |  | Optional. How the list of spaces is ordered. |
| `pageSize` | query | integer |  | The maximum number of spaces to return. |
| `pageToken` | query | string |  | A token, received from the previous search spaces call. |
| `query` | query | string |  | Required. A search query. |
| `useAdminAccess` | query | boolean |  | When `true`, the method runs using the user's Google Workspace administrator privileges. |
