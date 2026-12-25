# `gws drive revisions`

Google Drive API `v3` — resource `revisions`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.revisions.<method>`.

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

- HTTP: `DELETE files/{fileId}/revisions/{revisionId}`
- Scopes: `drive`, `drive.appdata`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `revisionId` | path | string | ✓ | The ID of the revision. |

### `get`

Gets a revision's metadata or content by ID. For more information, see Manage file revisions.

```bash
gws drive revisions get --params '{"fileId": "FILE_ID", "revisionId": "REVISION_ID"}'
```

- HTTP: `GET files/{fileId}/revisions/{revisionId}`
- Returns: `Revision`
- Binary content: add `"alt": "media"` and `-o FILE`
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `revisionId` | path | string | ✓ | The ID of the revision. |
| `acknowledgeAbuse` | query | boolean |  | Whether the user is acknowledging the risk of downloading known malware or other abusive files. Default `false`. |

### `list`

Lists a file's revisions. For more information, see Manage file revisions. **Important:** The list of revisions returned by this method might be incomplete for files with a large revision history, including frequently edited Google Docs, Sheets, and Slides. Older revisions might be omitted from the response, meaning the first revision returned may not be the oldest existing revision.

```bash
gws drive revisions list --params '{"fileId": "FILE_ID"}'
```

- HTTP: `GET files/{fileId}/revisions`
- Returns: `RevisionList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `pageSize` | query | integer |  | The maximum number of revisions to return. Default `200`. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |

### `update`  ⚠️ write

Updates a revision with patch semantics. For more information, see Manage file revisions.

```bash
gws drive revisions update --params '{"fileId": "FILE_ID", "revisionId": "REVISION_ID"}' --json '{…}'
```

- HTTP: `PATCH files/{fileId}/revisions/{revisionId}`
- Body `--json`: `Revision` — `lastModifyingUser`, `kind`, `md5Checksum`, `originalFilename`, `exportLinks`, `publishAuto`, `id`, `published`, …
- Returns: `Revision`
- Scopes: `drive`, `drive.appdata`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `fileId` | path | string | ✓ | The ID of the file. |
| `revisionId` | path | string | ✓ | The ID of the revision. |
