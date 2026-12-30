# `gcloud network-services agent-gateways`

Manage Network Services AgentGateways. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an AgentGateway.

```bash
gcloud network-services agent-gateways delete AGENT_GATEWAY
gcloud network-services agent-gateways delete my-agent-gateway --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a Agent Gateway.

```bash
gcloud network-services agent-gateways describe AGENT_GATEWAY
gcloud network-services agent-gateways describe my-agent-gateway --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export an AgentGateway.

```bash
gcloud network-services agent-gateways export AGENT_GATEWAY
gcloud network-services agent-gateways export my-agent-gateway --location=us-central1 --destination=my-agentgateway.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import an AgentGateway.

```bash
gcloud network-services agent-gateways import AGENT_GATEWAY
gcloud network-services agent-gateways import my-agent-gateway --location=us-central1 --source=my-agentgateway.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List AgentGateways.

```bash
gcloud network-services agent-gateways list --location
gcloud network-services agent-gateways list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
