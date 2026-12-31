# `gws drive files download`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `download`  ⚠️ write

Downloads the content of a file. For more information, see Download and export files. Operations are valid for 24 hours from the time of creation.

```bash
gws drive files download --params '{"fileId": "FILE_ID"}'
```

- Output: `{"name":"…","done":true,"error":{"code":1,"message":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file to download. |
| `mimeType` | string |  | Optional. The MIME type the file should be downloaded as. |
| `revisionId` | string |  | Optional. The revision ID of the file to download. |
