# `gws drive permissions`

Google Drive API `v3` — resource `permissions`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.permissions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a permission for a file or shared drive. |
| [`delete`](#delete) | ⚠️ | Deletes a permission. For more information, see Share files, folders, and drives. |
| [`get`](#get) |  | Gets a permission by ID. For more information, see Share files, folders, and drives. |
| [`list`](#list) |  | Lists a file's or shared drive's permissions. |
| [`update`](#update) | ⚠️ | Updates a permission with patch semantics. |

### `create`  ⚠️ write

Creates a permission for a file or shared drive. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission modifications (such as update or delete) on the same file, folder, or shared drive aren't supported across any users or clients; only the last update is applied.

```bash
gws drive permissions create --params '{"fileId": "FILE_ID"}' --json '{"role":"…","type":"…","expirationTime":"2026-01-01T09:00:00Z","allowFileDiscovery":true,"inheritedPermissionsDisabled":true}'
```

- Output: `{"id":"…","displayName":"…","role":"…","type":"…","emailAddress":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file or shared drive. |
| `emailMessage` | string |  | A plain text custom message to include in the notification email. |
| `enforceExpansiveAccess` | boolean |  | Deprecated: All requests use the expansive access rules. Default `false`. |
| `enforceSingleParent` | boolean |  | Deprecated: See `moveToNewOwnersRoot` for details. Default `false`. |
| `moveToNewOwnersRoot` | boolean |  | This parameter only takes effect if the item isn't in a shared drive and the request is attempting to transfer the ownership of the item. Default `false`. |
| `sendNotificationEmail` | boolean |  | Whether to send a notification email when sharing to users or groups. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `transferOwnership` | boolean |  | Whether to transfer ownership to the specified user and downgrade the current owner to a writer. Default `false`. |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator. Default `false`. |

### `delete`  ⚠️ write

Deletes a permission. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission modifications (such as update or delete) on the same file, folder, or shared drive aren't supported across any users or clients; only the last update is applied.

```bash
gws drive permissions delete --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file or shared drive. |
| `permissionId` | string | ✓ | The ID of the permission. |
| `enforceExpansiveAccess` | boolean |  | Deprecated: All requests use the expansive access rules. Default `false`. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator. Default `false`. |

### `get`

Gets a permission by ID. For more information, see Share files, folders, and drives.

```bash
gws drive permissions get --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}'
```

- Output: `{"id":"…","displayName":"…","role":"…","type":"…","emailAddress":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `permissionId` | string | ✓ | The ID of the permission. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator. Default `false`. |

### `list`

Lists a file's or shared drive's permissions. For more information, see Share files, folders, and drives.

```bash
gws drive permissions list --params '{"fileId": "FILE_ID"}'
```

- Output: `{"permissions":[{"id":"…","displayName":"…","role":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file or shared drive. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `pageSize` | integer |  | The maximum number of permissions to return. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator. Default `false`. |

### `update`  ⚠️ write

Updates a permission with patch semantics. For more information, see Share files, folders, and drives. **Warning:** Concurrent permission modifications (such as update or delete) on the same file, folder, or shared drive aren't supported across any users or clients; only the last update is applied.

```bash
gws drive permissions update --params '{"fileId": "FILE_ID", "permissionId": "PERMISSION_ID"}' --json '{"role":"…","type":"…","expirationTime":"2026-01-01T09:00:00Z","allowFileDiscovery":true,"inheritedPermissionsDisabled":true}'
```

- Output: `{"id":"…","displayName":"…","role":"…","type":"…","emailAddress":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file or shared drive. |
| `permissionId` | string | ✓ | The ID of the permission. |
| `enforceExpansiveAccess` | boolean |  | Deprecated: All requests use the expansive access rules. Default `false`. |
| `removeExpiration` | boolean |  | Whether to remove the expiration date. Default `false`. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `transferOwnership` | boolean |  | Whether to transfer ownership to the specified user and downgrade the current owner to a writer. Default `false`. |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator. Default `false`. |
