# `gws chat spaces patch`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates a space. For an example, see Update a space. If you're updating the `displayName` field and receive the error message `ALREADY_EXISTS`, try a different display name.. An existing space within the Google Workspace organization might already use this display name.

```bash
gws chat spaces patch --params '{"name": "spaces/SPACE_ID"}' --json '{"name":"…","displayName":"…","predefinedPermissionSettings":"COLLABORATION_SPACE","spaceDetails":{"description":"…","guidelines":"…"},"importMode":true}'
```

- Output: `{"name":"…","displayName":"…","type":"ROOM","importModeExpireTime":"2026-01-01T09:00:00Z","predefinedPermissionSettings":"COLLABORATION_SPACE"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Identifier. Resource name of the space. |
| `updateMask` | string |  | Required. The updated field paths, comma separated if there are multiple. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |
