# `gws script processes`

Apps Script API `v1` — resource `processes`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema script.processes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | List information about processes made by or on behalf of a user, such as process type and current status. |
| [`listScriptProcesses`](#listscriptprocesses) |  | List information about a script's executed processes, such as process type and current status. |

### `list`

List information about processes made by or on behalf of a user, such as process type and current status.

```bash
gws script processes list
```

- Output: `{"processes":[{"processStatus":"RUNNING","processType":"ADD_ON","projectName":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageSize` | integer |  | The maximum number of returned processes per page of results. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
| `userProcessFilter.deploymentId` | string |  | Optional field used to limit returned processes to those originating from projects with a specific deployment ID. |
| `userProcessFilter.endTime` | string |  | Optional field used to limit returned processes to those that completed on or before the given timestamp. |
| `userProcessFilter.functionName` | string |  | Optional field used to limit returned processes to those originating from a script function with the given function name. |
| `userProcessFilter.projectName` | string |  | Optional field used to limit returned processes to those originating from projects with project names containing a specific string. |
| `userProcessFilter.scriptId` | string |  | Optional field used to limit returned processes to those originating from projects with a specific script ID. |
| `userProcessFilter.startTime` | string |  | Optional field used to limit returned processes to those that were started on or after the given timestamp. |
| `userProcessFilter.statuses` | string[] |  | Optional field used to limit returned processes to those having one of the specified process statuses. |
| `userProcessFilter.types` | string[] |  | Optional field used to limit returned processes to those having one of the specified process types. |
| `userProcessFilter.userAccessLevels` | string[] |  | Optional field used to limit returned processes to those having one of the specified user access levels. One of: `USER_ACCESS_LEVEL_UNSPECIFIED`, `NONE`, `READ`, `WRITE`, `OWNER`. |

### `listScriptProcesses`

List information about a script's executed processes, such as process type and current status.

```bash
gws script processes listScriptProcesses
```

- Output: `{"nextPageToken":"…","processes":[{"processStatus":"RUNNING","processType":"ADD_ON","projectName":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageSize` | integer |  | The maximum number of returned processes per page of results. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |
| `scriptId` | string |  | The script ID of the project whose processes are listed. |
| `scriptProcessFilter.deploymentId` | string |  | Optional field used to limit returned processes to those originating from projects with a specific deployment ID. |
| `scriptProcessFilter.endTime` | string |  | Optional field used to limit returned processes to those that completed on or before the given timestamp. |
| `scriptProcessFilter.functionName` | string |  | Optional field used to limit returned processes to those originating from a script function with the given function name. |
| `scriptProcessFilter.startTime` | string |  | Optional field used to limit returned processes to those that were started on or after the given timestamp. |
| `scriptProcessFilter.statuses` | string[] |  | Optional field used to limit returned processes to those having one of the specified process statuses. |
| `scriptProcessFilter.types` | string[] |  | Optional field used to limit returned processes to those having one of the specified process types. |
| `scriptProcessFilter.userAccessLevels` | string[] |  | Optional field used to limit returned processes to those having one of the specified user access levels. One of: `USER_ACCESS_LEVEL_UNSPECIFIED`, `NONE`, `READ`, `WRITE`, `OWNER`. |
