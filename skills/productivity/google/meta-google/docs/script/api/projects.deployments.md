# `gws script projects deployments`

Apps Script API `v1` — resource `projects.deployments`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema script.projects.deployments.<method>`.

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
gws script projects deployments create --params '{"scriptId": "SCRIPT_ID"}' --json '{…}'
```

- HTTP: `POST v1/projects/{scriptId}/deployments`
- Body `--json`: `DeploymentConfig` — `description`, `scriptId`, `versionNumber`, `manifestFileName`
- Returns: `Deployment`
- Scopes: `script.deployments`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |

### `delete`  ⚠️ write

Deletes a deployment of an Apps Script project.

```bash
gws script projects deployments delete --params '{"scriptId": "SCRIPT_ID", "deploymentId": "DEPLOYMENT_ID"}'
```

- HTTP: `DELETE v1/projects/{scriptId}/deployments/{deploymentId}`
- Returns: `Empty`
- Scopes: `script.deployments`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `deploymentId` | path | string | ✓ | The deployment ID to be undeployed. |

### `get`

Gets a deployment of an Apps Script project.

```bash
gws script projects deployments get --params '{"scriptId": "SCRIPT_ID", "deploymentId": "DEPLOYMENT_ID"}'
```

- HTTP: `GET v1/projects/{scriptId}/deployments/{deploymentId}`
- Returns: `Deployment`
- Scopes: `script.deployments`, `script.deployments.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `deploymentId` | path | string | ✓ | The deployment ID. |

### `list`

Lists the deployments of an Apps Script project.

```bash
gws script projects deployments list --params '{"scriptId": "SCRIPT_ID"}'
```

- HTTP: `GET v1/projects/{scriptId}/deployments`
- Returns: `ListDeploymentsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `script.deployments`, `script.deployments.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `pageSize` | query | integer |  | The maximum number of deployments on each returned page. |
| `pageToken` | query | string |  | The token for continuing a previous list request on the next page. |

### `update`  ⚠️ write

Updates a deployment of an Apps Script project.

```bash
gws script projects deployments update --params '{"scriptId": "SCRIPT_ID", "deploymentId": "DEPLOYMENT_ID"}' --json '{…}'
```

- HTTP: `PUT v1/projects/{scriptId}/deployments/{deploymentId}`
- Body `--json`: `UpdateDeploymentRequest` — `deploymentConfig`
- Returns: `Deployment`
- Scopes: `script.deployments`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script project's Drive ID. |
| `deploymentId` | path | string | ✓ | The deployment ID for this deployment. |
