# `gws drive approvals comment`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `comment`  ⚠️ write

Comments on an approval. For more information, see Manage approvals. This sends a notification to both the initiator and the reviewers. Additionally, a message is also added to the approval activity log.

```bash
gws drive approvals comment --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{"message":"…"}'
```

- Output: `{"completeTime":"2026-01-01T09:00:00Z","reviewerResponses":[{"response":"NO_RESPONSE"}],"approvalId":"…","modifyTime":"2026-01-01T09:00:00Z","createTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | string | ✓ | Required. The ID of the approval to comment on. |
