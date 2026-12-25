# `gws drive replies`

Google Drive API `v3` — resource `replies`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.replies.<method>`.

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
gws drive replies create --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}' --json '{…}'
```

- HTTP: `POST files/{fileId}/comments/{commentId}/replies`
- Body `--json`: `Reply` — `author`, `htmlContent`, `content`, `deleted`, `assigneeEmailAddress`, `modifiedTime`, `id`, `mentionedEmailAddresses`, …
- Returns: `Reply`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |

### `delete`  ⚠️ write

Deletes a reply. For more information, see Manage comments and replies.

```bash
gws drive replies delete --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID", "replyId": "REPLY_ID"}'
```

- HTTP: `DELETE files/{fileId}/comments/{commentId}/replies/{replyId}`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |
| `replyId` | path | string | ✓ | The ID of the reply. |

### `get`

Gets a reply by ID. For more information, see Manage comments and replies.

```bash
gws drive replies get --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID", "replyId": "REPLY_ID"}'
```

- HTTP: `GET files/{fileId}/comments/{commentId}/replies/{replyId}`
- Returns: `Reply`
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |
| `replyId` | path | string | ✓ | The ID of the reply. |
| `includeDeleted` | query | boolean |  | Whether to return deleted replies. Default `false`. |

### `list`

Lists a comment's replies. For more information, see Manage comments and replies.

```bash
gws drive replies list --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID"}'
```

- HTTP: `GET files/{fileId}/comments/{commentId}/replies`
- Returns: `ReplyList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |
| `includeDeleted` | query | boolean |  | Whether to include deleted replies. Default `false`. |
| `pageSize` | query | integer |  | The maximum number of replies to return. Default `20`. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |

### `update`  ⚠️ write

Updates a reply with patch semantics. For more information, see Manage comments and replies.

```bash
gws drive replies update --params '{"fileId": "FILE_ID", "commentId": "COMMENT_ID", "replyId": "REPLY_ID"}' --json '{…}'
```

- HTTP: `PATCH files/{fileId}/comments/{commentId}/replies/{replyId}`
- Body `--json`: `Reply` — `author`, `htmlContent`, `content`, `deleted`, `assigneeEmailAddress`, `modifiedTime`, `id`, `mentionedEmailAddresses`, …
- Returns: `Reply`
- Scopes: `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `commentId` | path | string | ✓ | The ID of the comment. |
| `replyId` | path | string | ✓ | The ID of the reply. |
