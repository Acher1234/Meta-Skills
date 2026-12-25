# `gws chat users sections items`

Google Chat API `v1` — resource `users.sections.items`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.users.sections.items.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Lists items in a section. Only spaces can be section items. |
| [`move`](#move) | ⚠️ | Moves an item from one section to another. |

### `list`

Lists items in a section. Only spaces can be section items. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections` - `https://www.googleapis.com/auth/chat.users.sections.readonly`

```bash
gws chat users sections items list --params '{"parent": "users/USER_ID/sections/SECTION_ID"}'
```

- Output: `{"nextPageToken":"…","sectionItems":[{"name":"…","space":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The parent, which is the section resource name that owns this collection of section items. |
| `filter` | string |  | Optional. A query filter. Currently only supports filtering by space. |
| `pageSize` | integer |  | Optional. The maximum number of section items to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous list section items call. |

### `move`  ⚠️ write

Moves an item from one section to another. For example, if a section contains spaces, this method can be used to move a space to a different section. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections items move --params '{"name": "users/USER_ID/sections/SECTION_ID/items/ITEM_ID"}' --json '{"targetSection":"…"}'
```

- Output: `{"sectionItem":{"name":"…","space":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the section item to move. |
