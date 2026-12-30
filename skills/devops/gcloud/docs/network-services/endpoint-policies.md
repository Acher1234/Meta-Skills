# `gcloud network-services endpoint-policies`

Manage Network Services EndpointPolicies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete endpoint policy.

```bash
gcloud network-services endpoint-policies delete ENDPOINT_POLICY
gcloud network-services endpoint-policies delete my-endpoint-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe an endpoint policy.

```bash
gcloud network-services endpoint-policies describe ENDPOINT_POLICY
gcloud network-services endpoint-policies describe my-endpoint-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export endpoint policy.

```bash
gcloud network-services endpoint-policies export ENDPOINT_POLICY
gcloud network-services endpoint-policies export my-endpoint-policy --destination=my-endpoint-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import endpoint policy.

```bash
gcloud network-services endpoint-policies import ENDPOINT_POLICY
gcloud network-services endpoint-policies import my-endpoint-policy --source=my-endpoint-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List endpoint policies.

```bash
gcloud network-services endpoint-policies list --location
gcloud network-services endpoint-policies list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
