# `gws drive files update`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a file's metadata, content, or both. When calling this method, only populate fields in the request that you want to modify. When updating fields, some fields might be changed automatically, such as `modifiedDate`. This method supports patch semantics.

```bash
gws drive files update --params '{"fileId": "FILE_ID"}' --json '{…}' [--upload FILE]
```

- HTTP: `PATCH files/{fileId}`
- Body `--json`: `File` — `quotaBytesUsed`, `copyRequiresWriterPermission`, `webContentLink`, `folderColorRgb`, `headRevisionId`, `thumbnailLink`, `sha1Checksum`, `name`, …
- Returns: `File`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `addParents` | query | string |  | A comma-separated list of parent IDs to add. |
| `enforceSingleParent` | query | boolean |  | Deprecated: Adding files to multiple folders is no longer supported. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `keepRevisionForever` | query | boolean |  | Whether to set the `keepForever` field in the new head revision. Default `false`. |
| `ocrLanguage` | query | string |  | A language hint for OCR processing during image import (ISO 639-1 code). |
| `removeParents` | query | string |  | A comma-separated list of parent IDs to remove. |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useContentAsIndexableText` | query | boolean |  | Whether to use the uploaded content as indexable text. Default `false`. |
