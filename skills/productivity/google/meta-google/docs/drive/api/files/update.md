# `gws drive files update`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a file's metadata, content, or both. When calling this method, only populate fields in the request that you want to modify. When updating fields, some fields might be changed automatically, such as `modifiedDate`. This method supports patch semantics.

```bash
gws drive files update --params '{"fileId": "FILE_ID"}' --json '{"name":"…","description":"…","copyRequiresWriterPermission":true,"folderColorRgb":"…","contentRestrictions":[{"readOnly":true,"ownerRestricted":true,"restrictionTime":"2026-01-01T09:00:00Z"}]}' [--upload FILE]
```

- Output: `{"id":"…","name":"…","description":"…","quotaBytesUsed":"1","copyRequiresWriterPermission":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `addParents` | string |  | A comma-separated list of parent IDs to add. |
| `enforceSingleParent` | boolean |  | Deprecated: Adding files to multiple folders is no longer supported. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `keepRevisionForever` | boolean |  | Whether to set the `keepForever` field in the new head revision. Default `false`. |
| `ocrLanguage` | string |  | A language hint for OCR processing during image import (ISO 639-1 code). |
| `removeParents` | string |  | A comma-separated list of parent IDs to remove. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
| `useContentAsIndexableText` | boolean |  | Whether to use the uploaded content as indexable text. Default `false`. |
