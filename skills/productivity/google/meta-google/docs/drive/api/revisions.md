# `gws drive revisions`

Google Drive API `v3` — resource `revisions`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.revisions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Permanently deletes a file version. |
| [`get`](#get) |  | Gets a revision's metadata or content by ID. |
| [`list`](#list) |  | Lists a file's revisions. For more information, see Manage file revisions. |
| [`update`](#update) | ⚠️ | Updates a revision with patch semantics. |

### `delete`  ⚠️ write

Permanently deletes a file version. You can only delete revisions for files with binary content in Google Drive, like images or videos. Revisions for other files, like Google Docs or Sheets, and the last remaining file version can't be deleted. For more information, see Manage file revisions.

```bash
gws drive revisions delete --params '{"fileId": "FILE_ID", "revisionId": "REVISION_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `revisionId` | string | ✓ | The ID of the revision. |

### `get`

Gets a revision's metadata or content by ID. For more information, see Manage file revisions.

```bash
gws drive revisions get --params '{"fileId": "FILE_ID", "revisionId": "REVISION_ID"}'
```

- Output: `{"id":"…","lastModifyingUser":{"displayName":"…","emailAddress":"…","photoLink":"…"},"md5Checksum":"…","originalFilename":"…","publishAuto":true}`
- Binary content: add `"alt": "media"` and `-o FILE`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `revisionId` | string | ✓ | The ID of the revision. |
| `acknowledgeAbuse` | boolean |  | Whether the user is acknowledging the risk of downloading known malware or other abusive files. Default `false`. |

### `list`

Lists a file's revisions. For more information, see Manage file revisions. **Important:** The list of revisions returned by this method might be incomplete for files with a large revision history, including frequently edited Google Docs, Sheets, and Slides. Older revisions might be omitted from the response, meaning the first revision returned may not be the oldest existing revision.

```bash
gws drive revisions list --params '{"fileId": "FILE_ID"}'
```

- Output: `{"nextPageToken":"…","revisions":[{"id":"…","md5Checksum":"…","originalFilename":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `pageSize` | integer |  | The maximum number of revisions to return. Default `200`. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |

### `update`  ⚠️ write

Updates a revision with patch semantics. For more information, see Manage file revisions.

```bash
gws drive revisions update --params '{"fileId": "FILE_ID", "revisionId": "REVISION_ID"}' --json '{"publishAuto":true,"published":true,"publishedOutsideDomain":true,"keepForever":true}'
```

- Output: `{"id":"…","lastModifyingUser":{"displayName":"…","emailAddress":"…","photoLink":"…"},"md5Checksum":"…","originalFilename":"…","publishAuto":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `revisionId` | string | ✓ | The ID of the revision. |
