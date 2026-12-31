# `gcloud network-services agent-connectivity-templates`

Manage Network Services Agent Connectivity Templates. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an Agent Connectivity Template.

```bash
gcloud network-services agent-connectivity-templates delete AGENT_CONNECTIVITY_TEMPLATE
gcloud network-services agent-connectivity-templates delete my-agent-connectivity-template --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a Agent Connectivity Template.

```bash
gcloud network-services agent-connectivity-templates describe AGENT_CONNECTIVITY_TEMPLATE
gcloud network-services agent-connectivity-templates describe my-agent-connectivity-template --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export an Agent Connectivity Template.

```bash
gcloud network-services agent-connectivity-templates export AGENT_CONNECTIVITY_TEMPLATE
gcloud network-services agent-connectivity-templates export my-agent-connectivity-template --location=us-central1 --destination=my-agent-connectivity-template.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import an Agent Connectivity Template.

```bash
gcloud network-services agent-connectivity-templates import AGENT_CONNECTIVITY_TEMPLATE
gcloud network-services agent-connectivity-templates import my-agent-connectivity-template --location=us-central1 --source=my-agent-connectivity-template.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List Agent Connectivity Templates.

```bash
gcloud network-services agent-connectivity-templates list --location
gcloud network-services agent-connectivity-templates list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
