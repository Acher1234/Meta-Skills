# `gws drive approvals reassign`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `reassign`  ⚠️ write

Reassigns the reviewers on an approval.

```bash
gws drive approvals reassign --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals/{approvalId}:reassign`
- Body `--json`: `ReassignApprovalRequest` — `addReviewers`, `replaceReviewers`, `message`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval to reassign. |
