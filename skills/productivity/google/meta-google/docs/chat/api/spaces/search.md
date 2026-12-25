# `gws chat spaces search`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `search`

Returns a list of spaces in a Google Workspace organization. For an example, see Search for and manage spaces. When `use_admin_access` is set to `false`, the results are limited to spaces where the calling user is a joined member. To search with administrator privileges, set `use_admin_access` to `true`.

```bash
gws chat spaces search
```

- Output: `{"spaces":[{"name":"…","displayName":"…","type":"ROOM"}],"nextPageToken":"…","totalSize":1}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `orderBy` | string |  | Optional. How the list of spaces is ordered. |
| `pageSize` | integer |  | The maximum number of spaces to return. |
| `pageToken` | string |  | A token, received from the previous search spaces call. |
| `query` | string |  | Required. A search query. |
| `useAdminAccess` | boolean |  | When `true`, the method runs using the user's Google Workspace administrator privileges. |
