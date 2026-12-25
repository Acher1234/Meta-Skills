# `gws drive approvals start`

Google Drive API `v3`. Resource index: [approvals](../approvals.md) · syntax and flags: [shared](../../../shared.md).

### `start`  ⚠️ write

Starts an approval on a file. For more information, see Manage approvals.

```bash
gws drive approvals start --params '{"fileId": "FILE_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals:start`
- Body `--json`: `StartApprovalRequest` — `reviewerEmails`, `message`, `lockFile`, `fileContentChangeBehavior`, `dueTime`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is created on. |
