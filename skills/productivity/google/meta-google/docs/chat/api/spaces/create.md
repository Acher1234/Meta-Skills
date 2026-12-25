# `gws chat spaces create`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a space. Can be used to create a named space, or a group chat in `Import mode`. For an example, see Create a space.

```bash
gws chat spaces create --json '{…}'
```

- HTTP: `POST v1/spaces`
- Body `--json`: `Space` — `name`, `importModeExpireTime`, `predefinedPermissionSettings`, `spaceDetails`, `importMode`, `type`, `externalUserAllowed`, `spaceUri`, …
- Returns: `Space`
- Scopes: `chat.app.spaces`, `chat.app.spaces.create`, `chat.import`, `chat.spaces` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `requestId` | query | string |  | Optional. A unique ID for this request. |
