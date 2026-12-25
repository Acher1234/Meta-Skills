# `gws drive files list`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists the user's files. For more information, see Search for files and folders. This method accepts the `q` parameter, which is a search query combining one or more search terms. This method returns *all* files by default, including trashed files. If you don't want trashed files to appear in the list, use the `trashed=false` query parameter to remove trashed files from the results.

```bash
gws drive files list
```

- HTTP: `GET files`
- Returns: `FileList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `corpora` | query | string |  | Specifies a collection of items (files or documents) to which the query applies. |
| `corpus` | query | string |  | Deprecated: The source of files to list. One of: `domain`, `user`. |
| `driveId` | query | string |  | ID of the shared drive to search. |
| `includeItemsFromAllDrives` | query | boolean |  | Whether both My Drive and shared drive items should be included in results. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `includeTeamDriveItems` | query | boolean |  | Deprecated: Use `includeItemsFromAllDrives` instead. Default `false`. |
| `orderBy` | query | string |  | A comma-separated list of sort keys. |
| `pageSize` | query | integer |  | The maximum number of files to return. Default `100`. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
| `q` | query | string |  | A query for filtering the file results. |
| `spaces` | query | string |  | A comma-separated list of spaces to query within the corpora. Default `drive`. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | query | string |  | Deprecated: Use `driveId` instead. |
