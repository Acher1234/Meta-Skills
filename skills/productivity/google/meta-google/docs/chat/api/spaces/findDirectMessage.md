# `gws chat spaces findDirectMessage`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `findDirectMessage`

Returns the existing direct message with the specified user.

```bash
gws chat spaces findDirectMessage
```

- HTTP: `GET v1/spaces:findDirectMessage`
- Returns: `Space`
- Scopes: `chat.bot`, `chat.spaces`, `chat.spaces.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | query | string |  | Required. Resource name of the user to find direct message with. Format: `users/{user}`, where `{user}` is either the `id` for the person from the People API, or the `id` for the user in the Directory API. For example,… |
