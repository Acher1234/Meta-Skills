# `gws drive files copy`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `copy`  ⚠️ write

Creates a copy of a file and applies any requested updates with patch semantics. For more information, see Create and manage files.

```bash
gws drive files copy --params '{"fileId": "FILE_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/copy`
- Body `--json`: `File` — `quotaBytesUsed`, `copyRequiresWriterPermission`, `webContentLink`, `folderColorRgb`, `headRevisionId`, `thumbnailLink`, `sha1Checksum`, `name`, …
- Returns: `File`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.photos.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `copyComments` | query | boolean |  | Whether to copy the open (unresolved) comments associated with the file. Default `false`. |
| `enforceSingleParent` | query | boolean |  | Deprecated: Copying files into multiple folders is no longer supported. Default `false`. |
| `ignoreDefaultVisibility` | query | boolean |  | Whether to ignore the domain's default visibility settings for the created file. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `keepRevisionForever` | query | boolean |  | Whether to set the `keepForever` field in the new head revision. Default `false`. |
| `ocrLanguage` | query | string |  | A language hint for OCR processing during image import (ISO 639-1 code). |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
