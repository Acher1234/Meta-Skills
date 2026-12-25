# `gws script projects`

Apps Script API `v1` — resource `projects`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema script.projects.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a new, empty script project with no script files and a base manifest file. |
| [`get`](#get) |  | Gets a script project's metadata. |
| [`getContent`](#getcontent) |  | Gets the content of the script project, including the code source and metadata for each script file. |
| [`getMetrics`](#getmetrics) |  | Get metrics data for scripts, such as number of executions and active users. |
| [`updateContent`](#updatecontent) | ⚠️ | Updates the content of the specified script project. |

### `create`  ⚠️ write

Creates a new, empty script project with no script files and a base manifest file.

```bash
gws script projects create --json '{…}'
```

- HTTP: `POST v1/projects`
- Body `--json`: `CreateProjectRequest` — `title`, `parentId`
- Returns: `Project`
- Scopes: `script.projects`

### `get`

Gets a script project's metadata.

```bash
gws script projects get --params '{"scriptId": "SCRIPT_ID"}'
```

- HTTP: `GET v1/projects/{scriptId}`
- Returns: `Project`
- Scopes: `script.projects`, `script.projects.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |

### `getContent`

Gets the content of the script project, including the code source and metadata for each script file.

```bash
gws script projects getContent --params '{"scriptId": "SCRIPT_ID"}'
```

- HTTP: `GET v1/projects/{scriptId}/content`
- Returns: `Content`
- Scopes: `script.projects`, `script.projects.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `versionNumber` | query | integer |  | The version number of the project to retrieve. |

### `getMetrics`

Get metrics data for scripts, such as number of executions and active users.

```bash
gws script projects getMetrics --params '{"scriptId": "SCRIPT_ID"}'
```

- HTTP: `GET v1/projects/{scriptId}/metrics`
- Returns: `Metrics`
- Scopes: `script.metrics`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | Required field indicating the script to get metrics for. |
| `metricsFilter.deploymentId` | query | string |  | Optional field indicating a specific deployment to retrieve metrics from. |
| `metricsGranularity` | query | string |  | Required field indicating what granularity of metrics are returned. One of: `UNSPECIFIED_GRANULARITY`, `WEEKLY`, `DAILY`. |

### `updateContent`  ⚠️ write

Updates the content of the specified script project. This content is stored as the HEAD version, and is used when the script is executed as a trigger, in the script editor, in add-on preview mode, or as a web app or Apps Script API in development mode. This clears all the existing files in the project.

```bash
gws script projects updateContent --params '{"scriptId": "SCRIPT_ID"}' --json '{…}'
```

- HTTP: `PUT v1/projects/{scriptId}/content`
- Body `--json`: `Content` — `files`, `scriptId`
- Returns: `Content`
- Scopes: `script.projects`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
