# `gcloud agent-registry services`

Manage Service resources. Back to [index](index.md).

### `create`  ⚠️ write

Register a new service.

```bash
gcloud agent-registry services create SERVICE
gcloud agent-registry services create my-service --location=us-central1 --display-name="My Agent Service" --agent-spec-type=no-spec --interfaces="url=https://example.com/api,protocolBinding=http-json"
```

- `--location`: The location id of the service resource. To set the `location` attribute: *…
- `--display-name`: User-defined display name for the Service. Can have a maximum length of `63`…
- `--agent-spec-type`: The type of the agent spec content. _AGENT_SPEC_TYPE_ must be one of:…
- `--interfaces`: The connection details for the Service. *protocolBinding*::: The protocol…

Flags: `--agent-spec-content`, `--async`, `--description`, `--endpoint-spec-content`, `--endpoint-spec-type`, `--mcp-server-spec-content`, `--mcp-server-spec-type`, `--request-id`

### `delete`  ⚠️ write

Remove a registered service.

```bash
gcloud agent-registry services delete SERVICE
gcloud agent-registry services delete my-service --location=us-central1
```

- `--location`: The location id of the service resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`

### `describe`

Get details of a registered service.

```bash
gcloud agent-registry services describe SERVICE
gcloud agent-registry services describe my-service --location=us-central1
```

- `--location`: The location id of the service resource. To set the `location` attribute: *…

### `list`

List registered services.

```bash
gcloud agent-registry services list --location
gcloud agent-registry services list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Modify service parameters.

```bash
gcloud agent-registry services update SERVICE
gcloud agent-registry services update my-service --location=us-central1 --display-name="New Display Name"
```

- `--location`: The location id of the service resource. To set the `location` attribute: *…
- `--display-name`: User-defined display name for the Service. Can have a maximum length of `63`…

Flags: `--agent-spec-content`, `--async`, `--description`, `--endpoint-spec-content`, `--interfaces`, `--mcp-server-spec-content`, `--request-id` (+3 more: `--help`)
