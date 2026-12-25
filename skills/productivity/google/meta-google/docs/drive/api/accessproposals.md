# `gws drive accessproposals`

Google Drive API `v3` — resource `accessproposals`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.accessproposals.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Retrieves an access proposal by ID. |
| [`list`](#list) |  | List the access proposals on a file. |
| [`resolve`](#resolve) | ⚠️ | Approves or denies an access proposal. |

### `get`

Retrieves an access proposal by ID.

```bash
gws drive accessproposals get --params '{"fileId": "FILE_ID", "proposalId": "PROPOSAL_ID"}'
```

- HTTP: `GET files/{fileId}/accessproposals/{proposalId}`
- Returns: `AccessProposal`
- Scopes: `drive`, `drive.file`, `drive.metadata`, `drive.metadata.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the item the request is on. |
| `proposalId` | path | string | ✓ | Required. The ID of the access proposal to resolve. |

### `list`

List the access proposals on a file.

```bash
gws drive accessproposals list --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/accessproposals`
- Returns: `ListAccessProposalsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.file`, `drive.metadata`, `drive.metadata.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the item the request is on. |
| `pageSize` | query | integer |  | Optional. The number of results per page. |
| `pageToken` | query | string |  | Optional. The continuation token on the list of access requests. |

### `resolve`  ⚠️ write

Approves or denies an access proposal.

```bash
gws drive accessproposals resolve --params '{"fileId": "FILE_ID", "proposalId": "PROPOSAL_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/accessproposals/{proposalId}:resolve`
- Body `--json`: `ResolveAccessProposalRequest` — `role`, `view`, `action`, `sendNotification`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | Required. The ID of the item the request is on. |
| `proposalId` | path | string | ✓ | Required. The ID of the access proposal to resolve. |
