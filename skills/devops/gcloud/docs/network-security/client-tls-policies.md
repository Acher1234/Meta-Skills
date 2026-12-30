# `gcloud network-security client-tls-policies`

Manage Network Security ClientTlsPolicies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete ClientTlsPolicy.

```bash
gcloud network-security client-tls-policies delete CLIENT_TLS_POLICY
gcloud network-security client-tls-policies delete my-client-tls-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `export`

Export ClientTlsPolicy.

```bash
gcloud network-security client-tls-policies export CLIENT_TLS_POLICY
gcloud network-security client-tls-policies export my-client-tls-policy --destination=my-client-tls-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import ClientTlsPolicy.

```bash
gcloud network-security client-tls-policies import CLIENT_TLS_POLICY
gcloud network-security client-tls-policies import my-client-tls-policy --source=my-client-tls-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List ClientTlsPolicies.

```bash
gcloud network-security client-tls-policies list --location
gcloud network-security client-tls-policies list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
