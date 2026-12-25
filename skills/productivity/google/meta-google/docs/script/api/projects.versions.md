# `gws script projects versions`

Apps Script API `v1` — resource `projects.versions`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema script.projects.versions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a new immutable version using the current code, with a unique version number. |
| [`get`](#get) |  | Gets a version of a script project. |
| [`list`](#list) |  | List the versions of a script project. |

### `create`  ⚠️ write

Creates a new immutable version using the current code, with a unique version number.

```bash
gws script projects versions create --params '{"scriptId": "SCRIPT_ID"}' --json '{…}'
```

- HTTP: `POST v1/projects/{scriptId}/versions`
- Body `--json`: `Version` — `scriptId`, `description`, `createTime`, `versionNumber`
- Returns: `Version`
- Scopes: `script.projects`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |

### `get`

Gets a version of a script project.

```bash
gws script projects versions get --params '{"scriptId": "SCRIPT_ID", "versionNumber": 10}'
```

- HTTP: `GET v1/projects/{scriptId}/versions/{versionNumber}`
- Returns: `Version`
- Scopes: `script.projects`, `script.projects.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `versionNumber` | path | integer | ✓ | The version number. |

### `list`

List the versions of a script project.

```bash
gws script projects versions list --params '{"scriptId": "SCRIPT_ID"}'
```

- HTTP: `GET v1/projects/{scriptId}/versions`
- Returns: `ListVersionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `script.projects`, `script.projects.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `pageSize` | query | integer |  | The maximum number of versions on each returned page. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
