# `gws drive approvals cancel`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `cancel`  ⚠️ write

Cancels an approval. For more information, see Manage approvals. Updates the approval Status to `CANCELLED`. This can be called by any user with the `writer` permission on the file while the approval Status is `IN_PROGRESS`.

```bash
gws drive approvals cancel --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{"message":"…"}'
```

- Output: `{"completeTime":"2026-01-01T09:00:00Z","reviewerResponses":[{"response":"NO_RESPONSE"}],"approvalId":"…","modifyTime":"2026-01-01T09:00:00Z","createTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | string | ✓ | Required. The ID of the approval to cancel. |
