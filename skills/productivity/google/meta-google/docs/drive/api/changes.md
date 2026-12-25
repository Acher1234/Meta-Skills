# `gws drive changes`

Google Drive API `v3` — resource `changes`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.changes.<method>`.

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

- HTTP: `GET changes/startPageToken`
- Returns: `StartPageToken`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | query | string |  | The ID of the shared drive for which the starting pageToken for listing future changes from that shared drive will be returned. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | query | string |  | Deprecated: Use `driveId` instead. |

### `list`

Lists the changes for a user or shared drive. For more information, see Retrieve changes.

```bash
gws drive changes list --params '{"pageToken": "PAGE_TOKEN"}'
```

- HTTP: `GET changes`
- Returns: `ChangeList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageToken` | query | string | ✓ | The token for continuing a previous list request on the next page. |
| `driveId` | query | string |  | The shared drive from which changes will be returned. |
| `includeCorpusRemovals` | query | boolean |  | Whether changes should include the file resource if the file is still accessible by the user at the time of the request, even when a file was removed from the list of changes and there will be no further change entries… Default `false`. |
| `includeItemsFromAllDrives` | query | boolean |  | Whether both My Drive and shared drive items should be included in results. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `includeRemoved` | query | boolean |  | Whether to include changes indicating that items have been removed from the list of changes, for example by deletion or loss of access. Default `true`. |
| `includeTeamDriveItems` | query | boolean |  | Deprecated: Use `includeItemsFromAllDrives` instead. Default `false`. |
| `pageSize` | query | integer |  | The maximum number of changes to return. Default `100`. |
| `restrictToMyDrive` | query | boolean |  | Whether to restrict the results to changes inside the My Drive hierarchy. Default `false`. |
| `spaces` | query | string |  | A comma-separated list of spaces to query within the corpora. Default `drive`. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | query | string |  | Deprecated: Use `driveId` instead. |

### `watch`  ⚠️ write

Subscribes to changes for a user. For more information, see Notifications for resource changes.

```bash
gws drive changes watch --params '{"pageToken": "PAGE_TOKEN"}' --json '{…}'
```

- HTTP: `POST changes/watch`
- Body `--json`: `Channel` — `resourceUri`, `expiration`, `address`, `type`, `kind`, `resourceId`, `payload`, `params`, …
- Returns: `Channel`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageToken` | query | string | ✓ | The token for continuing a previous list request on the next page. |
| `driveId` | query | string |  | The shared drive from which changes will be returned. |
| `includeCorpusRemovals` | query | boolean |  | Whether changes should include the file resource if the file is still accessible by the user at the time of the request, even when a file was removed from the list of changes and there will be no further change entries… Default `false`. |
| `includeItemsFromAllDrives` | query | boolean |  | Whether both My Drive and shared drive items should be included in results. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `includeRemoved` | query | boolean |  | Whether to include changes indicating that items have been removed from the list of changes, for example by deletion or loss of access. Default `true`. |
| `includeTeamDriveItems` | query | boolean |  | Deprecated: Use `includeItemsFromAllDrives` instead. Default `false`. |
| `pageSize` | query | integer |  | The maximum number of changes to return. Default `100`. |
| `restrictToMyDrive` | query | boolean |  | Whether to restrict the results to changes inside the My Drive hierarchy. Default `false`. |
| `spaces` | query | string |  | A comma-separated list of spaces to query within the corpora. Default `drive`. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | query | string |  | Deprecated: Use `driveId` instead. |
