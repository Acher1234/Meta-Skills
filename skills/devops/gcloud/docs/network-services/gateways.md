# `gcloud network-services gateways`

Manage Network Services Gateways. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a gateway.

```bash
gcloud network-services gateways delete GATEWAY
gcloud network-services gateways delete my-gateway --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a gateway.

```bash
gcloud network-services gateways describe GATEWAY
gcloud network-services gateways describe my-gateway --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export the configuration for a gateway.

```bash
gcloud network-services gateways export GATEWAY
gcloud network-services gateways export my-gateway --destination=my-gateway.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import the configuration for a gateway.

```bash
gcloud network-services gateways import GATEWAY
gcloud network-services gateways import my-gateway --source=my-gateway.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List gateways.

```bash
gcloud network-services gateways list --location
gcloud network-services gateways list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
