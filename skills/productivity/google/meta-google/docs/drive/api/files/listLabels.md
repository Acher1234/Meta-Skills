# `gws drive files listLabels`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `listLabels`

Lists the labels on a file. For more information, see List labels on a file.

```bash
gws drive files listLabels --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/listLabels`
- Returns: `LabelList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID for the file. |
| `maxResults` | query | integer |  | The maximum number of labels to return per page. Default `100`. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
