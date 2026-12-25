# `gws drive approvals list`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists the approvals on a file.

```bash
gws drive approvals list --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/approvals`
- Returns: `ApprovalList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `pageSize` | query | integer |  | The maximum number of approvals to return. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
