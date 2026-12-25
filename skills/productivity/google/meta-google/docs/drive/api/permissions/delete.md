# `gws drive permissions delete`

Google Drive API `v3`. Resource index: [permissions](../permissions.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a permission. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission modifications (such as update or delete) on the same file, folder, or shared drive aren't supported across any users or clients; only the last update is applied.

```bash
gws drive permissions delete --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}'
```

- HTTP: `DELETE files/{fileId}/permissions/{permissionId}`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file or shared drive. |
| `permissionId` | path | string | ✓ | The ID of the permission. |
| `enforceExpansiveAccess` | query | boolean |  | Deprecated: All requests use the expansive access rules. Default `false`. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator. Default `false`. |
