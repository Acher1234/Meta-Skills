# `gws drive files watch`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `watch`  ⚠️ write

Subscribes to changes to a file. For more information, see Notifications for resource changes.

```bash
gws drive files watch --params '{"fileId": "FILE_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/watch`
- Body `--json`: `Channel` — `resourceUri`, `expiration`, `address`, `type`, `kind`, `resourceId`, `payload`, `params`, …
- Returns: `Channel`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `acknowledgeAbuse` | query | boolean |  | Whether the user is acknowledging the risk of downloading known malware or other abusive files. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
