# `gws chat spaces create`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a space. Can be used to create a named space, or a group chat in `Import mode`. For an example, see Create a space.

```bash
gws chat spaces create --json '{"name":"…","displayName":"…","predefinedPermissionSettings":"COLLABORATION_SPACE","spaceDetails":{"description":"…","guidelines":"…"},"importMode":true}'
```

- Output: `{"name":"…","displayName":"…","type":"ROOM","importModeExpireTime":"2026-01-01T09:00:00Z","predefinedPermissionSettings":"COLLABORATION_SPACE"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `requestId` | string |  | Optional. A unique ID for this request. |
