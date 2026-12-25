# `gws chat spaces create`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a space. Can be used to create a named space, or a group chat in `Import mode`. For an example, see Create a space. Supports the following types of authentication: - App authentication with administrator approval and one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.app.spaces.create` - `https://www.googleapis.com/auth/chat.app.spaces` - User authenticatio…

```bash
gws chat spaces create --json '{…}'
```

- HTTP: `POST v1/spaces`
- Body `--json`: `Space` — `externalUserAllowed`, `sessionState`, `importModeExpireTime`, `permissionSettings`, `singleUserBotDm`, `name`, `predefinedPermissionSettings`, `membershipCount`, …
- Returns: `Space`
- Scopes: `chat.app.spaces`, `chat.app.spaces.create`, `chat.import`, `chat.spaces` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `requestId` | query | string |  | Optional. A unique ID for this request. A random UUID is recommended. Specifying a request ID makes the request idempotent, which ensures that multiple identical requests with the same request ID result in only a single… |
