# `gws gmail users history`

Gmail API `v1` — resource `users.history`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.history.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Lists the history of all changes to the given mailbox. |

### `list`

Lists the history of all changes to the given mailbox. History results are returned in chronological order (increasing `historyId`). For more information, see Synchronize clients with Gmail.

```bash
gws gmail users history list --params '{"userId": "me"}'
```

- Output: `{"nextPageToken":"…","historyId":"1","history":[{"id":"1"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `historyTypes` | string[] |  | History types to be returned by the function One of: `messageAdded`, `messageDeleted`, `labelAdded`, `labelRemoved`. |
| `labelId` | string |  | Only return messages with a label matching the ID. |
| `maxResults` | integer |  | Maximum number of history records to return. Default `100`. |
| `pageToken` | string |  | Page token to retrieve a specific page of results in the list. |
| `startHistoryId` | string |  | Required. Returns history records after the specified `startHistoryId`. |
