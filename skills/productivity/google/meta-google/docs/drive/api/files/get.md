# `gws drive files get`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets a file's metadata or content by ID. For more information, see Search for files and folders. If you provide the URL parameter `alt=media`, then the response includes the file contents in the response body. Downloading content with `alt=media` only works if the file is stored in Drive. To download Google Docs, Sheets, and Slides use `files.export` instead.

```bash
gws drive files get --params '{"fileId": "FILE_ID"}'
```

- Output: `{"id":"…","name":"…","description":"…","quotaBytesUsed":"1","copyRequiresWriterPermission":true}`
- Binary content: add `"alt": "media"` and `-o FILE`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `acknowledgeAbuse` | boolean |  | Whether the user is acknowledging the risk of downloading known malware or other abusive files. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
