# `gws drive permissions update`

Google Drive API `v3`. Resource index: [permissions](../permissions.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a permission with patch semantics. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission modifications (such as update or delete) on the same file, folder, or shared drive aren't supported across any users or clients; only the last update is applied.

```bash
gws drive permissions update --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}' --json '{…}'
```

- HTTP: `PATCH files/{fileId}/permissions/{permissionId}`
- Body `--json`: `Permission` — `photoLink`, `expirationTime`, `id`, `role`, `permissionDetails`, `allowFileDiscovery`, `domain`, `inheritedPermissionsDisabled`, …
- Returns: `Permission`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file or shared drive. |
| `permissionId` | path | string | ✓ | The ID of the permission. |
| `enforceExpansiveAccess` | query | boolean |  | Deprecated: All requests use the expansive access rules. Default `false`. |
| `removeExpiration` | query | boolean |  | Whether to remove the expiration date. Default `false`. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `transferOwnership` | query | boolean |  | Whether to transfer ownership to the specified user and downgrade the current owner to a writer. Default `false`. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator. Default `false`. |
