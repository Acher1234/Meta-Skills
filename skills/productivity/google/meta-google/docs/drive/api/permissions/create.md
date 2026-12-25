# `gws drive permissions create`

Google Drive API `v3`. Resource index: [permissions](../permissions.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a permission for a file or shared drive. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission modifications (such as update or delete) on the same file, folder, or shared drive aren't supported across any users or clients; only the last update is applied.

```bash
gws drive permissions create --params '{"fileId": "FILE_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/permissions`
- Body `--json`: `Permission` — `photoLink`, `expirationTime`, `id`, `role`, `permissionDetails`, `allowFileDiscovery`, `domain`, `inheritedPermissionsDisabled`, …
- Returns: `Permission`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file or shared drive. |
| `emailMessage` | query | string |  | A plain text custom message to include in the notification email. |
| `enforceExpansiveAccess` | query | boolean |  | Deprecated: All requests use the expansive access rules. Default `false`. |
| `enforceSingleParent` | query | boolean |  | Deprecated: See `moveToNewOwnersRoot` for details. Default `false`. |
| `moveToNewOwnersRoot` | query | boolean |  | This parameter only takes effect if the item isn't in a shared drive and the request is attempting to transfer the ownership of the item. Default `false`. |
| `sendNotificationEmail` | query | boolean |  | Whether to send a notification email when sharing to users or groups. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `transferOwnership` | query | boolean |  | Whether to transfer ownership to the specified user and downgrade the current owner to a writer. Default `false`. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator. Default `false`. |
