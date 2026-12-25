# `gws drive replies`

Google Drive API `v3` — resource `replies`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.replies.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a reply to a comment. |
| [`delete`](#delete) | ⚠️ | Deletes a reply. For more information, see Manage comments and replies. |
| [`get`](#get) |  | Gets a reply by ID. For more information, see Manage comments and replies. |
| [`list`](#list) |  | Lists a comment's replies. |
| [`update`](#update) | ⚠️ | Updates a reply with patch semantics. |

### `create`  ⚠️ write

Creates a reply to a comment. For more information, see Manage comments and replies.

```bash
gws drive replies create --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}' --json '{"content":"…","action":"…","createdTime":"2026-01-01T09:00:00Z"}'
```

- Output: `{"id":"…","author":{"displayName":"…","emailAddress":"…","photoLink":"…"},"htmlContent":"…","content":"…","deleted":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |

### `delete`  ⚠️ write

Deletes a reply. For more information, see Manage comments and replies.

```bash
gws drive replies delete --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID", "replyId": "REPLY_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |
| `replyId` | string | ✓ | The ID of the reply. |

### `get`

Gets a reply by ID. For more information, see Manage comments and replies.

```bash
gws drive replies get --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID", "replyId": "REPLY_ID"}'
```

- Output: `{"id":"…","author":{"displayName":"…","emailAddress":"…","photoLink":"…"},"htmlContent":"…","content":"…","deleted":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |
| `replyId` | string | ✓ | The ID of the reply. |
| `includeDeleted` | boolean |  | Whether to return deleted replies. Default `false`. |

### `list`

Lists a comment's replies. For more information, see Manage comments and replies.

```bash
gws drive replies list --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}'
```

- Output: `{"nextPageToken":"…","replies":[{"id":"…","htmlContent":"…","content":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |
| `includeDeleted` | boolean |  | Whether to include deleted replies. Default `false`. |
| `pageSize` | integer |  | The maximum number of replies to return. Default `20`. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |

### `update`  ⚠️ write

Updates a reply with patch semantics. For more information, see Manage comments and replies.

```bash
gws drive replies update --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID", "replyId": "REPLY_ID"}' --json '{"content":"…","action":"…","createdTime":"2026-01-01T09:00:00Z"}'
```

- Output: `{"id":"…","author":{"displayName":"…","emailAddress":"…","photoLink":"…"},"htmlContent":"…","content":"…","deleted":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |
| `replyId` | string | ✓ | The ID of the reply. |
