# `gws drive approvals`

Google Drive API `v3` — resource `approvals`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.approvals.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`approve`](#approve) | ⚠️ | Approves an approval. For more information, see Manage approvals. |
| [`cancel`](#cancel) | ⚠️ | Cancels an approval. For more information, see Manage approvals. |
| [`comment`](#comment) | ⚠️ | Comments on an approval. For more information, see Manage approvals. |
| [`decline`](#decline) | ⚠️ | Declines an approval. For more information, see Manage approvals. |
| [`get`](#get) |  | Gets an approval by ID. For more information, see Manage approvals. |
| [`list`](#list) |  | Lists the approvals on a file. |
| [`reassign`](#reassign) | ⚠️ | Reassigns the reviewers on an approval. |
| [`start`](#start) | ⚠️ | Starts an approval on a file. |

### `approve`  ⚠️ write

Approves an approval. For more information, see Manage approvals.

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

### `cancel`  ⚠️ write

Cancels an approval. For more information, see Manage approvals.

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

### `comment`  ⚠️ write

Comments on an approval. For more information, see Manage approvals.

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

### `decline`  ⚠️ write

Declines an approval. For more information, see Manage approvals.

```bash
gws drive approvals decline --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals/{approvalId}:decline`
- Body `--json`: `DeclineApprovalRequest` — `message`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval to decline. |

### `get`

Gets an approval by ID. For more information, see Manage approvals.

```bash
gws drive approvals get --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}'
```

- HTTP: `GET files/{fileId}/approvals/{approvalId}`
- Returns: `Approval`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval. |

### `list`

Lists the approvals on a file.

```bash
gws drive approvals list --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/approvals`
- Returns: `ApprovalList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.metadata` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `pageSize` | query | integer |  | The maximum number of approvals to return. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |

### `reassign`  ⚠️ write

Reassigns the reviewers on an approval.

```bash
gws drive approvals reassign --params '{"fileId": "FILE_ID", "approvalId": "APPROVAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/approvals/{approvalId}:reassign`
- Body `--json`: `ReassignApprovalRequest` — `message`, `addReviewers`, `replaceReviewers`
- Returns: `Approval`
- Scopes: `drive`, `drive.file`, `drive.metadata`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the file that the approval is on. |
| `approvalId` | path | string | ✓ | Required. The ID of the approval to reassign. |

### `start`  ⚠️ write

Starts an approval on a file.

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
