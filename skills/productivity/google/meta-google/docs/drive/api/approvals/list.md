# `gws drive approvals list`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Lists the approvals on a file. For more information, see Manage approvals. By default, this method returns a minimal response that may not include the items array. To retrieve approval details, you must explicitly specify the fields you want using the `fields` query parameter. To return the exact fields you need, see Return specific fields.

```bash
gws drive approvals list --params '{"fileId": "FILE_ID"}'
```

- Output: `{"nextPageToken":"…","items":[{"completeTime":"2026-01-01T09:00:00Z","approvalId":"…","modifyTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is on. |
| `pageSize` | integer |  | The maximum number of approvals to return. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
