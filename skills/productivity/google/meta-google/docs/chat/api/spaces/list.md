# `gws chat spaces list`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists spaces the caller is a member of.

```bash
gws chat spaces list
```

- HTTP: `GET v1/spaces`
- Returns: `ListSpacesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.bot`, `chat.spaces`, `chat.spaces.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `filter` | query | string |  | Optional. A query filter. You can filter spaces by the space type (`space_type`). To filter by space type, you must specify valid enum value, such as `SPACE` or `GROUP_CHAT` (the `space_type` can't be `SPACE_TYPE_UNSPEC… |
| `pageSize` | query | integer |  | Optional. The maximum number of spaces to return. The service might return fewer than this value. If unspecified, at most 100 spaces are returned. The maximum value is 1000. If you use a value more than 1000, it's autom… |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list spaces call. Provide this parameter to retrieve the subsequent page. When paginating, the filter value should match the call that provided the page token. Passing a… |
