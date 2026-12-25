# `gws drive files download`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `download`  ⚠️ write

Downloads the content of a file.

```bash
gws drive files download --params '{"fileId": "FILE_ID"}'
```

- HTTP: `POST files/{fileId}/download`
- Returns: `Operation`
- Scopes: `drive`, `drive.file`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file to download. |
| `mimeType` | query | string |  | Optional. The MIME type the file should be downloaded as. This field can only be set when downloading Google Workspace documents. For a list of supported MIME types, see Export MIME types for Google Workspace documents.… |
| `revisionId` | query | string |  | Optional. The revision ID of the file to download. This field can only be set when downloading blob files, Google Docs, and Google Sheets. Returns `INVALID_ARGUMENT` if downloading a specific revision on the file is uns… |
