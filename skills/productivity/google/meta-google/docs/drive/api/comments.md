# `gws drive comments`

Google Drive API `v3` — resource `comments`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.comments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a comment on a file. |
| [`delete`](#delete) | ⚠️ | Deletes a comment. For more information, see Manage comments and replies. |
| [`get`](#get) |  | Gets a comment by ID. For more information, see Manage comments and replies. |
| [`list`](#list) |  | Lists a file's comments. For more information, see Manage comments and replies. |
| [`update`](#update) | ⚠️ | Updates a comment with patch semantics. |

### `create`  ⚠️ write

Creates a comment on a file. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments create --params '{"fileId": "FILE_ID"}' --json '{"content":"…","quotedFileContent":{"mimeType":"…","value":"…"},"createdTime":"2026-01-01T09:00:00Z","anchor":"…"}'
```

- Output: `{"id":"…","resolved":true,"assigneeEmailAddress":"…","deleted":true,"content":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |

### `delete`  ⚠️ write

Deletes a comment. For more information, see Manage comments and replies.

```bash
gws drive comments delete --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |

### `get`

Gets a comment by ID. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments get --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}'
```

- Output: `{"id":"…","resolved":true,"assigneeEmailAddress":"…","deleted":true,"content":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |
| `includeDeleted` | boolean |  | Whether to return deleted comments. Default `false`. |

### `list`

Lists a file's comments. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments list --params '{"fileId": "FILE_ID"}'
```

- Output: `{"comments":[{"id":"…","resolved":true,"assigneeEmailAddress":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `includeDeleted` | boolean |  | Whether to include deleted comments. Default `false`. |
| `pageSize` | integer |  | The maximum number of comments to return. Default `20`. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
| `startModifiedTime` | string |  | The minimum value of 'modifiedTime' for the result comments (RFC 3339 date-time). |

### `update`  ⚠️ write

Updates a comment with patch semantics. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments update --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}' --json '{"content":"…","quotedFileContent":{"mimeType":"…","value":"…"},"createdTime":"2026-01-01T09:00:00Z","anchor":"…"}'
```

- Output: `{"id":"…","resolved":true,"assigneeEmailAddress":"…","deleted":true,"content":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `commentId` | string | ✓ | The ID of the comment. |
