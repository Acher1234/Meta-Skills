# `gws drive approvals get`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets an approval by ID. For more information, see Manage approvals.

```bash
gws drive approvals get --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}'
```

- HTTP: `GET files/{fileId}/approvals/{approvalId}`
- Returns: `Approval`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval. |
