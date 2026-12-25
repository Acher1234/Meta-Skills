# `gws chat spaces list`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists spaces the caller is a member of. Group chats and DMs aren't listed until the first message is sent. For an example, see List spaces.

```bash
gws chat spaces list
```

- Output: `{"nextPageToken":"…","spaces":[{"name":"…","displayName":"…","type":"ROOM"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `filter` | string |  | Optional. A query filter. You can filter spaces by the space type (`space_type`). |
| `pageSize` | integer |  | Optional. The maximum number of spaces to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous list spaces call. |
