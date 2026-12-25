# `gws chat spaces findDirectMessage`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `findDirectMessage`

Returns the existing direct message with the specified user. If no direct message space is found, returns a `404 NOT_FOUND` error. For an example, see Find a direct message. With app authentication, returns the direct message space between the specified user and the calling Chat app. With user authentication, returns the direct message space between the specified user and the authenticated user.

```bash
gws chat spaces findDirectMessage
```

- Output: `{"name":"…","displayName":"…","type":"ROOM","importModeExpireTime":"2026-01-01T09:00:00Z","predefinedPermissionSettings":"COLLABORATION_SPACE"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string |  | Required. Resource name of the user to find direct message with. |
