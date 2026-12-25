# `gws chat spaces messages search`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `search`

Searches for messages in Google Chat that the calling user has access to.

```bash
gws chat spaces messages search --params '{"parent": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/messages:search`
- Body `--json`: `SearchMessagesRequest` — `filter`, `pageSize`, `view`, `pageToken`, `markupSyntax`, `orderBy`
- Returns: `SearchMessagesResponse`
- Scopes: `chat.messages`, `chat.messages.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space to search within. To search across all spaces the user has access to, set this field to `spaces/-`. Using any other value for `parent` results in an `INVALID_ARGUMENT` error. To… |
