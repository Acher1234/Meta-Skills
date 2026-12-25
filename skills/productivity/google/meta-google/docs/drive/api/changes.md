# `gws drive changes`

Google Drive API `v3` — resource `changes`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.changes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getStartPageToken`](#getstartpagetoken) |  | Gets the starting pageToken for listing future changes. |
| [`list`](#list) |  | Lists the changes for a user or shared drive. |
| [`watch`](#watch) | ⚠️ | Subscribes to changes for a user. |

### `getStartPageToken`

Gets the starting pageToken for listing future changes. For more information, see Retrieve changes.

```bash
gws drive changes getStartPageToken
```

- Output: `{"startPageToken":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `driveId` | string |  | The ID of the shared drive for which the starting pageToken for listing future changes from that shared drive will be returned. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | string |  | Deprecated: Use `driveId` instead. |

### `list`

Lists the changes for a user or shared drive. For more information, see Retrieve changes.

```bash
gws drive changes list --params '{"pageToken": "PAGE_TOKEN"}'
```

- Output: `{"changes":[{"type":"…","removed":true,"driveId":"…"}],"nextPageToken":"…","newStartPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageToken` | string | ✓ | The token for continuing a previous list request on the next page. |
| `driveId` | string |  | The shared drive from which changes will be returned. |
| `includeCorpusRemovals` | boolean |  | Whether changes should include the file resource if the file is still accessible by the user at the time of the request, even when a file was removed from the list of changes and there will be no further change entries… Default `false`. |
| `includeItemsFromAllDrives` | boolean |  | Whether both My Drive and shared drive items should be included in results. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `includeRemoved` | boolean |  | Whether to include changes indicating that items have been removed from the list of changes, for example by deletion or loss of access. Default `true`. |
| `includeTeamDriveItems` | boolean |  | Deprecated: Use `includeItemsFromAllDrives` instead. Default `false`. |
| `pageSize` | integer |  | The maximum number of changes to return. Default `100`. |
| `restrictToMyDrive` | boolean |  | Whether to restrict the results to changes inside the My Drive hierarchy. Default `false`. |
| `spaces` | string |  | A comma-separated list of spaces to query within the corpora. Default `drive`. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | string |  | Deprecated: Use `driveId` instead. |

### `watch`  ⚠️ write

Subscribes to changes for a user. For more information, see Notifications for resource changes.

```bash
gws drive changes watch --params '{"pageToken": "PAGE_TOKEN"}' --json '{"type":"…","address":"…","resourceUri":"…","expiration":"1","payload":true}'
```

- Output: `{"id":"…","type":"…","address":"…","resourceUri":"…","expiration":"1"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageToken` | string | ✓ | The token for continuing a previous list request on the next page. |
| `driveId` | string |  | The shared drive from which changes will be returned. |
| `includeCorpusRemovals` | boolean |  | Whether changes should include the file resource if the file is still accessible by the user at the time of the request, even when a file was removed from the list of changes and there will be no further change entries… Default `false`. |
| `includeItemsFromAllDrives` | boolean |  | Whether both My Drive and shared drive items should be included in results. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `includeRemoved` | boolean |  | Whether to include changes indicating that items have been removed from the list of changes, for example by deletion or loss of access. Default `true`. |
| `includeTeamDriveItems` | boolean |  | Deprecated: Use `includeItemsFromAllDrives` instead. Default `false`. |
| `pageSize` | integer |  | The maximum number of changes to return. Default `100`. |
| `restrictToMyDrive` | boolean |  | Whether to restrict the results to changes inside the My Drive hierarchy. Default `false`. |
| `spaces` | string |  | A comma-separated list of spaces to query within the corpora. Default `drive`. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | string |  | Deprecated: Use `driveId` instead. |
