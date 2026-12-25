# `gws script projects versions`

Apps Script API `v1` — resource `projects.versions`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema script.projects.versions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a new immutable version using the current code, with a unique version number. |
| [`get`](#get) |  | Gets a version of a script project. |
| [`list`](#list) |  | List the versions of a script project. |

### `create`  ⚠️ write

Creates a new immutable version using the current code, with a unique version number.

```bash
gws script projects versions create --params '{"scriptId": "SCRIPT_ID"}' --json '{"description":"…","versionNumber":1}'
```

- Output: `{"description":"…","scriptId":"…","createTime":"2026-01-01T09:00:00Z","versionNumber":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |

### `get`

Gets a version of a script project.

```bash
gws script projects versions get --params '{"scriptId": "SCRIPT_ID", "versionNumber": 10}'
```

- Output: `{"description":"…","scriptId":"…","createTime":"2026-01-01T09:00:00Z","versionNumber":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |
| `versionNumber` | integer | ✓ | The version number. |

### `list`

List the versions of a script project.

```bash
gws script projects versions list --params '{"scriptId": "SCRIPT_ID"}'
```

- Output: `{"versions":[{"description":"…","scriptId":"…","createTime":"2026-01-01T09:00:00Z"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |
| `pageSize` | integer |  | The maximum number of versions on each returned page. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
