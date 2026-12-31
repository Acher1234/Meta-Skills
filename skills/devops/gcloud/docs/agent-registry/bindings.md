# `gcloud agent-registry bindings`

Manage Binding resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new binding.

```bash
gcloud agent-registry bindings create BINDING
gcloud agent-registry bindings create my-binding --location=us-central1 --source-identifier=urn:agent:my-agent-1:projects:123:locations:us-central1:aiplatform:reasoningEngines:123 --target-identifier=urn:agent:my-agent-2:projects:123:locations:us-central1:aiplatform:reasoningEngines:456 --auth-provider-binding=projects/my-project/locations/us-central1/connectors/my-connector
```

- `--location`: The location id of the binding resource. To set the `location` attribute: *…
- `--source-identifier`: The identifier of the source Agent. Format: *…
- `--target-identifier`: The identifier of the target Agent, MCP Server, or Endpoint. Format: *…
- `--auth-provider-binding`: The resource name of the target AuthProvider. Format: *…

Flags: `--async`, `--auth-provider-binding-continue-uri`, `--auth-provider-binding-scopes`, `--description`, `--display-name`, `--request-id`

### `delete`  ⚠️ write

Delete a binding connection.

```bash
gcloud agent-registry bindings delete BINDING
gcloud agent-registry bindings delete my-binding --location=us-central1
```

- `--location`: The location id of the binding resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`

### `describe`

Retrieve binding details.

```bash
gcloud agent-registry bindings describe BINDING
gcloud agent-registry bindings describe my-binding --location=us-central1
```

- `--location`: The location id of the binding resource. To set the `location` attribute: *…

### `fetch-available`  ⚠️ write

fetch bindings.

```bash
gcloud agent-registry bindings fetch-available --location
gcloud agent-registry bindings fetch-available
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--source-identifier`, `--target-identifier`

### `list`

List bindings.

```bash
gcloud agent-registry bindings list --location
gcloud agent-registry bindings list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Modify binding parameters.

```bash
gcloud agent-registry bindings update BINDING
gcloud agent-registry bindings update my-binding --location=us-central1 --display-name="Updated Binding Name"
```

- `--location`: The location id of the binding resource. To set the `location` attribute: *…
- `--display-name`: User-defined display name for the Binding. Can have a maximum length of `63`…

Flags: `--async`, `--auth-provider-binding`, `--auth-provider-binding-continue-uri`, `--auth-provider-binding-scopes`, `--description`, `--request-id`, `--source-identifier`, `--target-identifier` (+6 more: `--help`)
