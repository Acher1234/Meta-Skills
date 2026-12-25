# `gws drive files export`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `export`

Exports a Google Workspace document to the requested MIME type and returns exported byte content. For more information, see Download and export files. Note that the exported content is limited to 10 MB.

```bash
gws drive files export --params '{"fileId": "FILE_ID", "mimeType": "MIME_TYPE"}'
```

- Binary content: add `"alt": "media"` and `-o FILE`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `mimeType` | string | ✓ | Required. The MIME type of the format requested for this export. |
