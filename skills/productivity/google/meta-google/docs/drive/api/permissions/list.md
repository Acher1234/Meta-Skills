# `gws drive permissions list`

Google Drive API `v3`. Resource index: [permissions](../permissions.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists a file's or shared drive's permissions. For more information, see Share files, folders, and drives.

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
