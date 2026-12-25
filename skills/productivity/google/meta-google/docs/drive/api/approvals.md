# `gws drive approvals`

Google Drive API `v3` — resource `approvals`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.approvals.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`approve`](approvals/approve.md) | ⚠️ | Approves an approval. For more information, see Manage approvals. This is used to update the ReviewerResponse of the re… |
| [`cancel`](approvals/cancel.md) | ⚠️ | Cancels an approval. For more information, see Manage approvals. Updates the approval Status to `CANCELLED`. This can b… |
| [`comment`](approvals/comment.md) | ⚠️ | Comments on an approval. For more information, see Manage approvals. This sends a notification to both the initiator an… |
| [`decline`](approvals/decline.md) | ⚠️ | Declines an approval. For more information, see Manage approvals. This is used to update the ReviewerResponse of the re… |
| [`get`](approvals/get.md) |  | Gets an approval by ID. For more information, see Manage approvals. |
| [`list`](approvals/list.md) |  | Lists the approvals on a file. |
| [`reassign`](approvals/reassign.md) | ⚠️ | Reassigns the reviewers on an approval. |
| [`start`](approvals/start.md) | ⚠️ | Starts an approval on a file. |
