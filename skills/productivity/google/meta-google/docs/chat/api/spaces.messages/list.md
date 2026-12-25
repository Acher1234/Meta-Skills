# `gws chat spaces messages list`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists messages in a space that the caller is a member of, including messages from blocked members and spaces. System messages, like those announcing new space members, aren't included. If you list messages from a space with no messages, the response is an empty object. When using a REST/HTTP interface, the response contains an empty JSON object, `{}`. For an example, see List messages.

```bash
gws chat spaces messages list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/messages`
- Returns: `ListMessagesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.app.messages.readonly`, `chat.import`, `chat.messages`, `chat.messages.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space to list messages from. |
| `filter` | query | string |  | Optional. A query filter. You can filter messages by date (`create_time`) and thread (`thread.name`). |
| `markupSyntax` | query | string |  | Optional. Specifies the desired output syntax for the Chat message `formatted_text` field. One of: `MARKUP_SYNTAX_UNSPECIFIED`, `MARKUP_SYNTAX_CHAT`, `MARKUP_SYNTAX_MARKDOWN`. |
| `orderBy` | query | string |  | Optional. How the list of messages is ordered. |
| `pageSize` | query | integer |  | Optional. The maximum number of messages returned. |
| `pageToken` | query | string |  | Optional. A page token received from a previous list messages call. |
| `showDeleted` | query | boolean |  | Optional. Whether to include deleted messages. |
