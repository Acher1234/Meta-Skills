# `gws gmail users messages list`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists the messages in the user's mailbox. For more information, see List Gmail messages.

```bash
gws gmail users messages list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/messages`
- Returns: `ListMessagesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.readonly`, `gmail.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `includeSpamTrash` | query | boolean |  | Include messages from `SPAM` and `TRASH` in the results. Default `false`. |
| `labelIds` | query | string[] |  | Only return messages with labels that match all of the specified label IDs. |
| `maxResults` | query | integer |  | Maximum number of messages to return. Default `100`. |
| `pageToken` | query | string |  | Page token to retrieve a specific page of results in the list. |
| `q` | query | string |  | Only return messages matching the specified query. |
