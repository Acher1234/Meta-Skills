# `gws drive files watch`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `watch`  ⚠️ write

Subscribes to changes to a file. For more information, see Notifications for resource changes.

```bash
gws drive files watch --params '{"fileId": "FILE_ID"}' --json '{"type":"…","address":"…","resourceUri":"…","expiration":"1","payload":true}'
```

- Output: `{"id":"…","type":"…","address":"…","resourceUri":"…","expiration":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `acknowledgeAbuse` | boolean |  | Whether the user is acknowledging the risk of downloading known malware or other abusive files. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
