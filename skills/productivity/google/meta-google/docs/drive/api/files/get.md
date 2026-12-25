# `gws drive files get`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets a file's metadata or content by ID. For more information, see Search for files and folders. If you provide the URL parameter `alt=media`, then the response includes the file contents in the response body. Downloading content with `alt=media` only works if the file is stored in Drive. To download Google Docs, Sheets, and Slides use `files.export` instead.

```bash
gws drive files get --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}`
- Returns: `File`
- Binary content: add `"alt": "media"` and `-o FILE`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `acknowledgeAbuse` | query | boolean |  | Whether the user is acknowledging the risk of downloading known malware or other abusive files. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
