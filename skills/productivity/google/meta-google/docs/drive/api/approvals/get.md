# `gws drive approvals get`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Gets an approval by ID. For more information, see Manage approvals.

```bash
gws drive approvals get --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}'
```

- Output: `{"completeTime":"2026-01-01T09:00:00Z","reviewerResponses":[{"response":"NO_RESPONSE"}],"approvalId":"…","modifyTime":"2026-01-01T09:00:00Z","createTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | string | ✓ | Required. The ID of the approval. |
