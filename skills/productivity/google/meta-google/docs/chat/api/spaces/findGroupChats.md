# `gws chat spaces findGroupChats`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `findGroupChats`

Returns all spaces with `spaceType == GROUP_CHAT`, whose human memberships contain exactly the calling user, and the users specified in `FindGroupChatsRequest.users`. Only members that have joined the conversation are supported. For an example, see Find group chats.

```bash
gws chat spaces findGroupChats
```

- Output: `{"nextPageToken":"…","spaces":[{"name":"…","displayName":"…","type":"ROOM"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageSize` | integer |  | Optional. The maximum number of spaces to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous call to find group chats. |
| `spaceView` | string |  | Requested space view type. One of: `SPACE_VIEW_UNSPECIFIED`, `SPACE_VIEW_RESOURCE_NAME_ONLY`, `SPACE_VIEW_EXPANDED`. |
| `users` | string[] |  | Optional. Resource names of all human users in group chat with the calling user. |
