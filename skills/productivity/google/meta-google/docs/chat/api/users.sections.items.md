# `gws chat users sections items`

Google Chat API `v1` — resource `users.sections.items`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.sections.items.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Lists items in a section. Only spaces can be section items. For details, see Create and organize sections in Google Cha… |
| [`move`](#move) | ⚠️ | Moves an item from one section to another. |

### `list`

Lists items in a section. Only spaces can be section items. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections` - `https://www.googleapis.com/auth/chat.users.sections.readonly`

```bash
gws chat users sections items list --params '{"parent": "users/USER_ID/sections/SECTION_ID"}'
```

- HTTP: `GET v1/users/{usersId}/sections/{sectionsId}/items`
- Returns: `ListSectionItemsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.users.sections`, `chat.users.sections.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent, which is the section resource name that owns this collection of section items. Only supports listing section items for the calling user. When you're filtering by space, use the wildcard `-` to sear… |
| `filter` | query | string |  | Optional. A query filter. Currently only supports filtering by space. For example, `space = spaces/{space}`. Invalid queries are rejected with an `INVALID_ARGUMENT` error. |
| `pageSize` | query | integer |  | Optional. The maximum number of section items to return. The service may return fewer than this value. If unspecified, at most 10 section items will be returned. The maximum value is 100. If you use a value more than 10… |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list section items call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided should match the call that provided the page token.… |

### `move`  ⚠️ write

Moves an item from one section to another.

```bash
gws chat users sections items move --params '{"name": "users/USER_ID/sections/SECTION_ID/items/ITEM_ID"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/sections/{sectionsId}/items/{itemsId}:move`
- Body `--json`: `MoveSectionItemRequest` — `targetSection`
- Returns: `MoveSectionItemResponse`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the section item to move. Format: `users/{user}/sections/{section}/items/{item}` |
