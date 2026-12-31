# `gcloud apihub apis versions operations`

Manage Api Operation resources. Back to [index](index.md).

### `create`  ⚠️ write

Create apiOperations.

```bash
gcloud apihub apis versions operations create OPERATION
gcloud apihub apis versions operations create
```

- `--location`: For resources [operation, deployments], provides fallback value for resource…

Flags: `--api`, `--attributes`, `--deployments`, `--details-deprecated`, `--details-description`, `--documentation-external-uri`, `--http-operation-method`, `--http-operation-path`, `--http-operation-path-description`, `--mcp-tool-annotations-additional-hints`, `--mcp-tool-annotations-destructive-hint`, `--mcp-tool-annotations-idempotent-hint`, `--mcp-tool-annotations-open-world-hint`, `--mcp-tool-annotations-read-only-hint`, `--mcp-tool-annotations-title`, `--mcp-tool-description`, `--mcp-tool-input-schema-json`, `--mcp-tool-name`, `--mcp-tool-output-schema-json`, `--mcp-tool-title` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete apiOperations.

```bash
gcloud apihub apis versions operations delete OPERATION
gcloud apihub apis versions operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

Flags: `--api`, `--version`

### `describe`

Describe apiOperations.

```bash
gcloud apihub apis versions operations describe OPERATION
gcloud apihub apis versions operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

Flags: `--api`, `--version`

### `list`

List apiOperations.

```bash
gcloud apihub apis versions operations list --version
gcloud apihub apis versions operations list
```

- `--version`: ID of the version or fully qualified identifier for the version. To set the…
- `--location`: The location id of the version resource. To set the `location` attribute: *…

Flags: `--api`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update apiOperations.

```bash
gcloud apihub apis versions operations update OPERATION
gcloud apihub apis versions operations update my-operation --version=my-version --api=my-api --details-description="New Description" --project=my-project --location=us-central1
```

- `--location`: For resources [operation, deployments], provides fallback value for resource…
- `--version`: The version id of the operation resource. To set the `version` attribute: *…
- `--api`: The api id of the operation resource. To set the `api` attribute: * provide…
- `--details-description`: Description of the operation behavior. For OpenAPI spec, this will map to…

Flags: `--attributes`, `--deployments`, `--details-deprecated`, `--documentation-external-uri`, `--http-operation-method`, `--http-operation-path`, `--http-operation-path-description`, `--mcp-tool-annotations-additional-hints`, `--mcp-tool-annotations-destructive-hint`, `--mcp-tool-annotations-idempotent-hint`, `--mcp-tool-annotations-open-world-hint`, `--mcp-tool-annotations-read-only-hint`, `--mcp-tool-annotations-title`, `--mcp-tool-description`, `--mcp-tool-input-schema-json`, `--mcp-tool-name`, `--mcp-tool-output-schema-json`, `--mcp-tool-title` (+10 more: `--help`)
