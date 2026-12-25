# `gws drive approvals approve`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `approve`  ⚠️ write

Approves an approval. For more information, see Manage approvals. This is used to update the ReviewerResponse of the requesting user with a Response of `APPROVED`. If this is the last required reviewer response, this also completes the approval and sets the approval Status to `APPROVED`.

```bash
gws drive approvals approve --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals/{approvalId}:approve`
- Body `--json`: `ApproveApprovalRequest` — `message`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval to approve. |
