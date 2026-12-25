# `gws drive permissions get`

Google Drive API `v3`. Resource index: [permissions](../permissions.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets a permission by ID. For more information, see Share files, folders, and drives.

```bash
gws drive permissions get --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}'
```

- HTTP: `GET files/{fileId}/permissions/{permissionId}`
- Returns: `Permission`
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `permissionId` | path | string | ✓ | The ID of the permission. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator. Default `false`. |
