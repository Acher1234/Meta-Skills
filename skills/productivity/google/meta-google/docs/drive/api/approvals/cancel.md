# `gws drive approvals cancel`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `cancel`  ⚠️ write

Cancels an approval. For more information, see Manage approvals. Updates the approval Status to `CANCELLED`. This can be called by any user with the `writer` permission on the file while the approval Status is `IN_PROGRESS`.

```bash
gws drive approvals cancel --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals/{approvalId}:cancel`
- Body `--json`: `CancelApprovalRequest` — `message`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval to cancel. |
