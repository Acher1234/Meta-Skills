# `gcloud network-security tls-inspection-policies`

Manage Network Security TLS Inspection Policies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete TLS Inspection Policy.

```bash
gcloud network-security tls-inspection-policies delete TLS_INSPECTION_POLICY
gcloud network-security tls-inspection-policies delete my-tls-inspection-policy --location=$REGION
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `export`

Export TLS Inspection Policy.

```bash
gcloud network-security tls-inspection-policies export TLS_INSPECTION_POLICY
gcloud network-security tls-inspection-policies export my-tls-inspection-policy --destination=my-tls-inspection-policy.yaml --location=$REGION
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import TLS Inspection Policy.

```bash
gcloud network-security tls-inspection-policies import TLS_INSPECTION_POLICY
gcloud network-security tls-inspection-policies import my-tls-inspection-policy --source=my-tls-inspection-policy.yaml --location=$REGION
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List TLS Inspection Policies.

```bash
gcloud network-security tls-inspection-policies list --location
gcloud network-security tls-inspection-policies list --location=$REGION
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
