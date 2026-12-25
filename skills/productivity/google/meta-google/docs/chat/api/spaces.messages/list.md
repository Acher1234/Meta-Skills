# `gws chat spaces messages list`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists messages in a space that the caller is a member of, including messages from blocked members and spaces.

```bash
gws chat spaces messages list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messages`
- Returns: `ListMessagesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.app.messages.readonly`, `chat.import`, `chat.messages`, `chat.messages.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space to list messages from. Format: `spaces/{space}` |
| `filter` | query | string |  | Optional. A query filter. You can filter messages by date (`create_time`) and thread (`thread.name`). To filter messages by the date they were created, specify the `create_time` with a timestamp in RFC-3339 format and d… |
| `markupSyntax` | query | string |  | Optional. Specifies the desired output syntax for the Chat message `formatted_text` field. One of: `MARKUP_SYNTAX_UNSPECIFIED`, `MARKUP_SYNTAX_CHAT`, `MARKUP_SYNTAX_MARKDOWN`. |
| `orderBy` | query | string |  | Optional. How the list of messages is ordered. Specify a value to order by an ordering operation. Valid ordering operation values are as follows: - `ASC` for ascending. - `DESC` for descending. The default ordering is `… |
| `pageSize` | query | integer |  | Optional. The maximum number of messages returned. The service might return fewer messages than this value. If unspecified, at most 25 are returned. The maximum value is 1000. If you use a value more than 1000, it's aut… |
| `pageToken` | query | string |  | Optional. A page token received from a previous list messages call. Provide this parameter to retrieve the subsequent page. When paginating, all other parameters provided should match the call that provided the page tok… |
| `showDeleted` | query | boolean |  | Optional. Whether to include deleted messages. Deleted messages include deleted time and metadata about their deletion, but message content is unavailable. |
