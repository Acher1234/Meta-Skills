# `gcloud network-security gateway-security-policies`

Manage Network Security Gateway Security Policies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete Gateway Security Policy.

```bash
gcloud network-security gateway-security-policies delete GATEWAY_SECURITY_POLICY
gcloud network-security gateway-security-policies delete my-gateway-security-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `export`

Export Gateway Security Policy.

```bash
gcloud network-security gateway-security-policies export GATEWAY_SECURITY_POLICY
gcloud network-security gateway-security-policies export my-gateway-security-policy --destination=my-gateway-security-policy-list.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import Gateway Security Policy.

```bash
gcloud network-security gateway-security-policies import GATEWAY_SECURITY_POLICY
gcloud network-security gateway-security-policies import my-gateway-security-policy --source=my-gateway-security-policy-list.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List Gateway Security Policies.

```bash
gcloud network-security gateway-security-policies list --location
gcloud network-security gateway-security-policies list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
