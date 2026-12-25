# `gws drive files list`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists the user's files. For more information, see Search for files and folders. This method accepts the `q` parameter, which is a search query combining one or more search terms. This method returns *all* files by default, including trashed files. If you don't want trashed files to appear in the list, use the `trashed=false` query parameter to remove trashed files from the results.

```bash
gws drive files list
```

- Output: `{"nextPageToken":"…","files":[{"id":"…","name":"…","description":"…"}],"incompleteSearch":true}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `corpora` | string |  | Specifies a collection of items (files or documents) to which the query applies. |
| `corpus` | string |  | Deprecated: The source of files to list. One of: `domain`, `user`. |
| `driveId` | string |  | ID of the shared drive to search. |
| `includeItemsFromAllDrives` | boolean |  | Whether both My Drive and shared drive items should be included in results. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `includeTeamDriveItems` | boolean |  | Deprecated: Use `includeItemsFromAllDrives` instead. Default `false`. |
| `orderBy` | string |  | A comma-separated list of sort keys. |
| `pageSize` | integer |  | The maximum number of files to return. Default `100`. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
| `q` | string |  | A query for filtering the file results. |
| `spaces` | string |  | A comma-separated list of spaces to query within the corpora. Default `drive`. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `teamDriveId` | string |  | Deprecated: Use `driveId` instead. |
