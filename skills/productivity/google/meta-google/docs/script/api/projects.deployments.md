# `gws script projects deployments`

Apps Script API `v1` — resource `projects.deployments`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema script.projects.deployments.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a deployment of an Apps Script project. |
| [`delete`](#delete) | ⚠️ | Deletes a deployment of an Apps Script project. |
| [`get`](#get) |  | Gets a deployment of an Apps Script project. |
| [`list`](#list) |  | Lists the deployments of an Apps Script project. |
| [`update`](#update) | ⚠️ | Updates a deployment of an Apps Script project. |

### `create`  ⚠️ write

Creates a deployment of an Apps Script project.

```bash
gws script projects deployments create --params '{"scriptId": "SCRIPT_ID"}' --json '{"description":"…","versionNumber":1,"manifestFileName":"…"}'
```

- Output: `{"updateTime":"2026-01-01T09:00:00Z","entryPoints":[{"entryPointType":"WEB_APP"}],"deploymentId":"…","deploymentConfig":{"description":"…","scriptId":"…","versionNumber":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |

### `delete`  ⚠️ write

Deletes a deployment of an Apps Script project.

```bash
gws script projects deployments delete --params '{"scriptId": "SCRIPT_ID", "deploymentId": "DEPLOYMENT_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |
| `deploymentId` | string | ✓ | The deployment ID to be undeployed. |

### `get`

Gets a deployment of an Apps Script project.

```bash
gws script projects deployments get --params '{"scriptId": "SCRIPT_ID", "deploymentId": "DEPLOYMENT_ID"}'
```

- Output: `{"updateTime":"2026-01-01T09:00:00Z","entryPoints":[{"entryPointType":"WEB_APP"}],"deploymentId":"…","deploymentConfig":{"description":"…","scriptId":"…","versionNumber":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |
| `deploymentId` | string | ✓ | The deployment ID. |

### `list`

Lists the deployments of an Apps Script project.

```bash
gws script projects deployments list --params '{"scriptId": "SCRIPT_ID"}'
```

- Output: `{"nextPageToken":"…","deployments":[{"updateTime":"2026-01-01T09:00:00Z","deploymentId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |
| `pageSize` | integer |  | The maximum number of deployments on each returned page. |
| `pageToken` | string |  | The token for continuing a previous list request on the next page. |

### `update`  ⚠️ write

Updates a deployment of an Apps Script project.

```bash
gws script projects deployments update --params '{"scriptId": "SCRIPT_ID", "deploymentId": "DEPLOYMENT_ID"}' --json '{"deploymentConfig":{"description":"…","versionNumber":1,"manifestFileName":"…"}}'
```

- Output: `{"updateTime":"2026-01-01T09:00:00Z","entryPoints":[{"entryPointType":"WEB_APP"}],"deploymentId":"…","deploymentConfig":{"description":"…","scriptId":"…","versionNumber":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script project's Drive ID. |
| `deploymentId` | string | ✓ | The deployment ID for this deployment. |
