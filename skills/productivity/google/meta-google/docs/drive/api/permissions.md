# `gws drive permissions`

Google Drive API `v3` — resource `permissions`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.permissions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a permission for a file or shared drive. |
| [`delete`](#delete) | ⚠️ | Deletes a permission. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission mo… |
| [`get`](#get) |  | Gets a permission by ID. For more information, see Share files, folders, and drives. |
| [`list`](#list) |  | Lists a file's or shared drive's permissions. |
| [`update`](#update) | ⚠️ | Updates a permission with patch semantics. |

### `create`  ⚠️ write

Creates a permission for a file or shared drive.

```bash
gws drive permissions create --params '{"fileId": "FILE_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/permissions`
- Body `--json`: `Permission` — `deleted`, `emailAddress`, `expirationTime`, `role`, `type`, `view`, `displayName`, `kind`, …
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

### `list`

Lists a file's or shared drive's permissions.

```bash
gws drive permissions list --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/permissions`
- Returns: `PermissionList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file or shared drive. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `pageSize` | query | integer |  | The maximum number of permissions to return. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator. Default `false`. |

### `update`  ⚠️ write

Updates a permission with patch semantics.

```bash
gws drive permissions update --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}' --json '{…}'
```

- HTTP: `PATCH files/{fileId}/permissions/{permissionId}`
- Body `--json`: `Permission` — `deleted`, `emailAddress`, `expirationTime`, `role`, `type`, `view`, `displayName`, `kind`, …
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
