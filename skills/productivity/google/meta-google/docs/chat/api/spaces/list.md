# `gws chat spaces list`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists spaces the caller is a member of. Group chats and DMs aren't listed until the first message is sent. For an example, see List spaces.

```bash
gws chat spaces list
```

- HTTP: `GET v1/spaces`
- Returns: `ListSpacesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.bot`, `chat.spaces`, `chat.spaces.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `filter` | query | string |  | Optional. A query filter. You can filter spaces by the space type (`space_type`). |
| `pageSize` | query | integer |  | Optional. The maximum number of spaces to return. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list spaces call. |
