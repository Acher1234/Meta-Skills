# `gws drive approvals reassign`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `reassign`  ⚠️ write

Reassigns the reviewers on an approval. For more information, see Manage approvals. Adds or replaces reviewers in the ReviewerResponse of the approval. This can be called by any user with the `writer` permission on the file while the approval Status is `IN_PROGRESS` and the Response for the reviewer being reassigned is `NO_RESPONSE`.

```bash
gws drive approvals reassign --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{"message":"…","addReviewers":[{"addedReviewerEmail":"…"}],"replaceReviewers":[{"addedReviewerEmail":"…","removedReviewerEmail":"…"}]}'
```

- Output: `{"completeTime":"2026-01-01T09:00:00Z","reviewerResponses":[{"response":"NO_RESPONSE"}],"approvalId":"…","modifyTime":"2026-01-01T09:00:00Z","createTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | string | ✓ | Required. The ID of the approval to reassign. |
