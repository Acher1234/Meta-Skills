# `gws chat spaces get`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns details about a space.

```bash
gws chat spaces get --params '{"name": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}`
- Returns: `Space`
- Scopes: `chat.admin.spaces`, `chat.admin.spaces.readonly`, `chat.app.spaces`, `chat.bot` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the space, in the form `spaces/{space}`. Format: `spaces/{space}` |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |
