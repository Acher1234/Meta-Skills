# `gws gmail users messages list`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists the messages in the user's mailbox. For more information, see List Gmail messages.

```bash
gws gmail users messages list --params '{"userId": "me"}'
```

- Output: `{"nextPageToken":"…","messages":[{"id":"…","raw":"…","sizeEstimate":1}],"resultSizeEstimate":1}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `includeSpamTrash` | boolean |  | Include messages from `SPAM` and `TRASH` in the results. Default `false`. |
| `labelIds` | string[] |  | Only return messages with labels that match all of the specified label IDs. |
| `maxResults` | integer |  | Maximum number of messages to return. Default `100`. |
| `pageToken` | string |  | Page token to retrieve a specific page of results in the list. |
| `q` | string |  | Only return messages matching the specified query. |
