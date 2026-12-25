# `gws drive approvals start`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `start`  ⚠️ write

Starts an approval on a file. For more information, see Manage approvals.

```bash
gws drive approvals start --params '{"fileId": "FILE_ID"}' --json '{"reviewerEmails":["…"],"message":"…","lockFile":true,"fileContentChangeBehavior":"RESET_APPROVAL","dueTime":"2026-01-01T09:00:00Z"}'
```

- Output: `{"completeTime":"2026-01-01T09:00:00Z","reviewerResponses":[{"response":"NO_RESPONSE"}],"approvalId":"…","modifyTime":"2026-01-01T09:00:00Z","createTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the file that the approval is created on. |
