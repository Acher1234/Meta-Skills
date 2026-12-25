# `gws chat spaces findGroupChats`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `findGroupChats`

Returns all spaces with `spaceType == GROUP_CHAT`, whose human memberships contain exactly the calling user, and the users specified in `FindGroupChatsRequest.users`.

```bash
gws chat spaces findGroupChats
```

- HTTP: `GET v1/spaces:findGroupChats`
- Returns: `FindGroupChatsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.memberships`, `chat.memberships.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Optional. The maximum number of spaces to return. The service might return fewer than this value. If unspecified, at most 10 spaces are returned. The maximum value is 30. If you use a value more than 30, it's automatica… |
| `pageToken` | query | string |  | Optional. A page token, received from a previous call to find group chats. Provide this parameter to retrieve the subsequent page. When paginating, all other parameters provided should match the call that provided the t… |
| `spaceView` | query | string |  | Requested space view type. One of: `SPACE_VIEW_UNSPECIFIED`, `SPACE_VIEW_RESOURCE_NAME_ONLY`, `SPACE_VIEW_EXPANDED`. |
| `users` | query | string[] |  | Optional. Resource names of all human users in group chat with the calling user. Chat apps can't be included in the request. The maximum number of users that can be specified in a single request is `49`. Format: `users/… |
