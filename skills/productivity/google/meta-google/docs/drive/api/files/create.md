# `gws drive files create`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a file. For more information, see Create and manage files. This method supports an */upload* URI and accepts uploaded media with the following characteristics: - *Maximum file size:* 5,120 GB - *Accepted Media MIME types:* `*/*` (Specify a valid MIME type, rather than the literal `*/*` value. The literal `*/*` is only used to indicate that any valid MIME type can be uploaded.

```bash
gws drive files create --json '{"name":"…","description":"…","copyRequiresWriterPermission":true,"folderColorRgb":"…","contentRestrictions":[{"readOnly":true,"ownerRestricted":true,"restrictionTime":"2026-01-01T09:00:00Z"}]}' [--upload FILE]
```

- Output: `{"id":"…","name":"…","description":"…","quotaBytesUsed":"1","copyRequiresWriterPermission":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `enforceSingleParent` | boolean |  | Deprecated: Creating files in multiple folders is no longer supported. Default `false`. |
| `ignoreDefaultVisibility` | boolean |  | Whether to ignore the domain's default visibility settings for the created file. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `keepRevisionForever` | boolean |  | Whether to set the `keepForever` field in the new head revision. Default `false`. |
| `ocrLanguage` | string |  | A language hint for OCR processing during image import (ISO 639-1 code). |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useContentAsIndexableText` | boolean |  | Whether to use the uploaded content as indexable text. Default `false`. |
