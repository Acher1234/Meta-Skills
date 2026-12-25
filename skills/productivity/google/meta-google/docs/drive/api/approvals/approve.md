# `gws drive approvals approve`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `approve`  ⚠️ write

Approves an approval. For more information, see Manage approvals. This is used to update the ReviewerResponse of the requesting user with a Response of `APPROVED`. If this is the last required reviewer response, this also completes the approval and sets the approval Status to `APPROVED`.

```bash
gws drive approvals approve --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{"message":"…"}'
```

- Output: `{"completeTime":"2026-01-01T09:00:00Z","reviewerResponses":[{"response":"NO_RESPONSE"}],"approvalId":"…","modifyTime":"2026-01-01T09:00:00Z","createTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | string | ✓ | Required. The ID of the approval to approve. |
