# `gws chat spaces get`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns details about a space. For an example, see Get details about a space.

```bash
gws chat spaces get --params '{"name": "spaces/SPACE_ID"}'
```

- Output: `{"name":"…","displayName":"…","type":"ROOM","importModeExpireTime":"2026-01-01T09:00:00Z","predefinedPermissionSettings":"COLLABORATION_SPACE"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the space, in the form `spaces/{space}`. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |
