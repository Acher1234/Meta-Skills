# `gws drive accessproposals`

Google Drive API `v3` — resource `accessproposals`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.accessproposals.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Retrieves an access proposal by ID. |
| [`list`](#list) |  | List the access proposals on a file. |
| [`resolve`](#resolve) | ⚠️ | Approves or denies an access proposal. |

### `get`

Retrieves an access proposal by ID. For more information, see Manage pending access proposals.

```bash
gws drive accessproposals get --params '{"fileId": "FILE_ID", "proposalId": "PROPOSAL_ID"}'
```

- Output: `{"requesterEmailAddress":"…","rolesAndViews":[{"role":"…","view":"…"}],"requestMessage":"…","recipientEmailAddress":"…","proposalId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the item the request is on. |
| `proposalId` | string | ✓ | Required. The ID of the access proposal to resolve. |

### `list`

List the access proposals on a file. For more information, see Manage pending access proposals. Note: Only approvers are able to list access proposals on a file. If the user isn't an approver, a 403 error is returned.

```bash
gws drive accessproposals list --params '{"fileId": "FILE_ID"}'
```

- Output: `{"nextPageToken":"…","accessProposals":[{"requesterEmailAddress":"…","requestMessage":"…","recipientEmailAddress":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the item the request is on. |
| `pageSize` | integer |  | Optional. The number of results per page. |
| `pageToken` | string |  | Optional. The continuation token on the list of access requests. |

### `resolve`  ⚠️ write

Approves or denies an access proposal. For more information, see Manage pending access proposals.

```bash
gws drive accessproposals resolve --params '{"fileId": "FILE_ID", "proposalId": "PROPOSAL_ID"}' --json '{"role":["…"],"view":"…","action":"ACCEPT","sendNotification":true}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | Required. The ID of the item the request is on. |
| `proposalId` | string | ✓ | Required. The ID of the access proposal to resolve. |
