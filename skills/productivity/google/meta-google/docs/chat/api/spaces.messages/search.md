# `gws chat spaces messages search`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `search`

Searches for messages in Google Chat that the calling user has access to. Returns a list of messages matching the search criteria. To search across all spaces the user has access to, set `parent` to `spaces/-`. Using any other value for `parent` results in an `INVALID_ARGUMENT` error.

```bash
gws chat spaces messages search --params '{"parent": "spaces/SPACE_ID"}' --json '{"orderBy":"…","pageSize":1,"markupSyntax":"MARKUP_SYNTAX_CHAT","filter":"…","view":"SEARCH_MESSAGES_VIEW_BASIC"}'
```

- Output: `{"results":[{"read":true,"spaceMuteSetting":"UNMUTED"}],"nextPageToken":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The resource name of the space to search within. |
