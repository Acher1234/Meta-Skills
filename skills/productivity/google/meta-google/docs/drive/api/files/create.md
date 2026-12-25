# `gws drive files create`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a file. For more information, see Create and manage files. This method supports an */upload* URI and accepts uploaded media with the following characteristics: - *Maximum file size:* 5,120 GB - *Accepted Media MIME types:* `*/*` (Specify a valid MIME type, rather than the literal `*/*` value. The literal `*/*` is only used to indicate that any valid MIME type can be uploaded. For more inf…

```bash
gws drive files create --json '{…}' [--upload FILE]
```

- HTTP: `POST files`
- Body `--json`: `File` — `iconLink`, `contentHints`, `appProperties`, `writersCanShare`, `name`, `trashed`, `inheritedPermissionsDisabled`, `fileExtension`, …
- Returns: `File`
- Scopes: `drive`, `drive.appdata`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `enforceSingleParent` | query | boolean |  | Deprecated: Creating files in multiple folders is no longer supported. Default `false`. |
| `ignoreDefaultVisibility` | query | boolean |  | Whether to ignore the domain's default visibility settings for the created file. Default `false`. |
| `includeLabels` | query | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | query | string |  | Specifies which additional view's permissions to include in the response. |
| `keepRevisionForever` | query | boolean |  | Whether to set the `keepForever` field in the new head revision. Default `false`. |
| `ocrLanguage` | query | string |  | A language hint for OCR processing during image import (ISO 639-1 code). |
| `supportsAllDrives` | query | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | query | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useContentAsIndexableText` | query | boolean |  | Whether to use the uploaded content as indexable text. Default `false`. |
