# `gcloud network-security server-tls-policies`

Manage Network Security ServerTlsPolicies. Back to [index](index.md).

### `create`  ⚠️ write

Create a ServerTlsPolicy.

```bash
gcloud network-security server-tls-policies create SERVER_TLS_POLICY
gcloud network-security server-tls-policies create my-server-tls-policy --location=global --client-validation-mode=reject-invalid --client-validation-trust-config=projects/my-project/locations/global/trustConfigs/my-trust-config
gcloud network-security server-tls-policies create my-server-tls-policy --location=global --client-validation-mode=allow-validation-relaxations --client-validation-trust-config=projects/my-project/locations/global/trustConfigs/my-trust-config --client-validation-relaxations=allow-missing-eku,allow-expired-leaf-certificate
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--client-validation-mode`: Specifies how the client connection is handled when the client presents an…
- `--client-validation-trust-config`: Reference to the Certificate Manager TrustConfig resource…
- `--client-validation-relaxations`: List of validation relaxations to apply when `--client-validation-mode` is set…

Flags: `--allow-open`, `--async`, `--client-validation-ca-grpc-endpoint`, `--client-validation-ca-plugin-instance`, `--description`, `--labels`, `--server-certificate-grpc-endpoint`, `--server-certificate-plugin-instance`

### `delete`  ⚠️ write

Delete ServerTlsPolicy.

```bash
gcloud network-security server-tls-policies delete SERVER_TLS_POLICY
gcloud network-security server-tls-policies delete my-server-tls-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe ServerTlsPolicy.

```bash
gcloud network-security server-tls-policies describe SERVER_TLS_POLICY
gcloud network-security server-tls-policies describe my-server-tls-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export ServerTlsPolicy.

```bash
gcloud network-security server-tls-policies export SERVER_TLS_POLICY
gcloud network-security server-tls-policies export my-server-tls-policy --destination=my-server-tls-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import ServerTlsPolicy.

```bash
gcloud network-security server-tls-policies import SERVER_TLS_POLICY
gcloud network-security server-tls-policies import my-server-tls-policy --source=my-server-tls-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List ServerTlsPolicies.

```bash
gcloud network-security server-tls-policies list
gcloud network-security server-tls-policies list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a ServerTlsPolicy.

```bash
gcloud network-security server-tls-policies update SERVER_TLS_POLICY
gcloud network-security server-tls-policies update my-tls-policy --location=global --client-validation-mode=reject-invalid
gcloud network-security server-tls-policies update my-tls-policy --location=global --client-validation-mode=allow-validation-relaxations --client-validation-relaxations=allow-missing-eku,allow-expired-leaf-certificate
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--client-validation-mode`: Determines how the server handles connections when the client presents an…
- `--client-validation-relaxations`: List of X.509 certificate validation relaxations to apply when…

Flags: `--allow-open`, `--async`, `--client-validation-ca-grpc-endpoint`, `--client-validation-ca-plugin-instance`, `--description`, `--server-certificate-grpc-endpoint`, `--server-certificate-plugin-instance` (+4 more: `--help`)
