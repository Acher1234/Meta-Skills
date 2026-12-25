# `gws drive comments`

Google Drive API `v3` — resource `comments`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.comments.<method>`.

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
gws drive comments create --params '{"fileId": "FILE_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/comments`
- Body `--json`: `Comment` — `resolved`, `assigneeEmailAddress`, `id`, `deleted`, `content`, `author`, `quotedFileContent`, `modifiedTime`, …
- Returns: `Comment`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |

### `delete`  ⚠️ write

Deletes a comment. For more information, see Manage comments and replies.

```bash
gws drive comments delete --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}'
```

- HTTP: `DELETE files/{fileId}/comments/{commentId}`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |

### `get`

Gets a comment by ID. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments get --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}'
```

- HTTP: `GET files/{fileId}/comments/{commentId}`
- Returns: `Comment`
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |
| `includeDeleted` | query | boolean |  | Whether to return deleted comments. Default `false`. |

### `list`

Lists a file's comments. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments list --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/comments`
- Returns: `CommentList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `includeDeleted` | query | boolean |  | Whether to include deleted comments. Default `false`. |
| `pageSize` | query | integer |  | The maximum number of comments to return. Default `20`. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
| `startModifiedTime` | query | string |  | The minimum value of 'modifiedTime' for the result comments (RFC 3339 date-time). |

### `update`  ⚠️ write

Updates a comment with patch semantics. For more information, see Manage comments and replies. Required: The `fields` parameter must be set. To return the exact fields you need, see Return specific fields.

```bash
gws drive comments update --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}' --json '{…}'
```

- HTTP: `PATCH files/{fileId}/comments/{commentId}`
- Body `--json`: `Comment` — `resolved`, `assigneeEmailAddress`, `id`, `deleted`, `content`, `author`, `quotedFileContent`, `modifiedTime`, …
- Returns: `Comment`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |
