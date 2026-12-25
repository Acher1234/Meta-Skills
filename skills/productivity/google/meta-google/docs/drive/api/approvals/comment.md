# `gws drive approvals comment`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `comment`  ⚠️ write

Comments on an approval. For more information, see Manage approvals. This sends a notification to both the initiator and the reviewers. Additionally, a message is also added to the approval activity log.

```bash
gws drive approvals comment --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals/{approvalId}:comment`
- Body `--json`: `CommentApprovalRequest` — `message`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval to comment on. |
