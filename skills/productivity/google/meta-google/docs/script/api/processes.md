# `gws script processes`

Apps Script API `v1` — resource `processes`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema script.processes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | List information about processes made by or on behalf of a user, such as process type and current status. |
| [`listScriptProcesses`](#listscriptprocesses) |  | List information about a script's executed processes, such as process type and current status. |

### `list`

List information about processes made by or on behalf of a user, such as process type and current status.

```bash
gws script processes list
```

- HTTP: `GET v1/processes`
- Returns: `ListUserProcessesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `script.processes`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of returned processes per page of results. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
| `userProcessFilter.deploymentId` | query | string |  | Optional field used to limit returned processes to those originating from projects with a specific deployment ID. |
| `userProcessFilter.endTime` | query | string |  | Optional field used to limit returned processes to those that completed on or before the given timestamp. |
| `userProcessFilter.functionName` | query | string |  | Optional field used to limit returned processes to those originating from a script function with the given function name. |
| `userProcessFilter.projectName` | query | string |  | Optional field used to limit returned processes to those originating from projects with project names containing a specific string. |
| `userProcessFilter.scriptId` | query | string |  | Optional field used to limit returned processes to those originating from projects with a specific script ID. |
| `userProcessFilter.startTime` | query | string |  | Optional field used to limit returned processes to those that were started on or after the given timestamp. |
| `userProcessFilter.statuses` | query | string[] |  | Optional field used to limit returned processes to those having one of the specified process statuses. |
| `userProcessFilter.types` | query | string[] |  | Optional field used to limit returned processes to those having one of the specified process types. |
| `userProcessFilter.userAccessLevels` | query | string[] |  | Optional field used to limit returned processes to those having one of the specified user access levels. One of: `USER_ACCESS_LEVEL_UNSPECIFIED`, `NONE`, `READ`, `WRITE`, `OWNER`. |

### `listScriptProcesses`

List information about a script's executed processes, such as process type and current status.

```bash
gws script processes listScriptProcesses
```

- HTTP: `GET v1/processes:listScriptProcesses`
- Returns: `ListScriptProcessesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `script.processes`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of returned processes per page of results. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |
| `scriptId` | query | string |  | The script ID of the project whose processes are listed. |
| `scriptProcessFilter.deploymentId` | query | string |  | Optional field used to limit returned processes to those originating from projects with a specific deployment ID. |
| `scriptProcessFilter.endTime` | query | string |  | Optional field used to limit returned processes to those that completed on or before the given timestamp. |
| `scriptProcessFilter.functionName` | query | string |  | Optional field used to limit returned processes to those originating from a script function with the given function name. |
| `scriptProcessFilter.startTime` | query | string |  | Optional field used to limit returned processes to those that were started on or after the given timestamp. |
| `scriptProcessFilter.statuses` | query | string[] |  | Optional field used to limit returned processes to those having one of the specified process statuses. |
| `scriptProcessFilter.types` | query | string[] |  | Optional field used to limit returned processes to those having one of the specified process types. |
| `scriptProcessFilter.userAccessLevels` | query | string[] |  | Optional field used to limit returned processes to those having one of the specified user access levels. One of: `USER_ACCESS_LEVEL_UNSPECIFIED`, `NONE`, `READ`, `WRITE`, `OWNER`. |
