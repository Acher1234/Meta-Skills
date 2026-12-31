# `gws drive files copy`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `copy`  ⚠️ write

Creates a copy of a file and applies any requested updates with patch semantics. For more information, see Create and manage files.

```bash
gws drive files copy --params '{"fileId": "FILE_ID"}' --json '{"name":"…","description":"…","copyRequiresWriterPermission":true,"folderColorRgb":"…","contentRestrictions":[{"readOnly":true,"ownerRestricted":true,"restrictionTime":"2026-01-01T09:00:00Z"}]}'
```

- Output: `{"id":"…","name":"…","description":"…","quotaBytesUsed":"1","copyRequiresWriterPermission":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `copyComments` | boolean |  | Whether to copy the open (unresolved) comments associated with the file. Default `false`. |
| `enforceSingleParent` | boolean |  | Deprecated: Copying files into multiple folders is no longer supported. Default `false`. |
| `ignoreDefaultVisibility` | boolean |  | Whether to ignore the domain's default visibility settings for the created file. Default `false`. |
| `includeLabels` | string |  | A comma-separated list of IDs of labels to include in the `labelInfo` part of the response. |
| `includePermissionsForView` | string |  | Specifies which additional view's permissions to include in the response. |
| `keepRevisionForever` | boolean |  | Whether to set the `keepForever` field in the new head revision. Default `false`. |
| `ocrLanguage` | string |  | A language hint for OCR processing during image import (ISO 639-1 code). |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
