# `gws gmail users history`

Gmail API `v1` — resource `users.history`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.history.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Lists the history of all changes to the given mailbox. |

### `list`

Lists the history of all changes to the given mailbox.

```bash
gws gmail users history list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/history`
- Returns: `ListHistoryResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.readonly`, `gmail.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `historyTypes` | query | string[] |  | History types to be returned by the function One of: `messageAdded`, `messageDeleted`, `labelAdded`, `labelRemoved`. |
| `labelId` | query | string |  | Only return messages with a label matching the ID. |
| `maxResults` | query | integer |  | Maximum number of history records to return. Default `100`. |
| `pageToken` | query | string |  | Page token to retrieve a specific page of results in the list. |
| `startHistoryId` | query | string |  | Required. Returns history records after the specified `startHistoryId`. The supplied `startHistoryId` should be obtained from the `historyId` of a message, thread, or previous `list` response. History IDs increase chron… |
