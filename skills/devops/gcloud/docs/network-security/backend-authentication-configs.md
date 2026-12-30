# `gcloud network-security backend-authentication-configs`

Manage Network Security BackendAuthenticationConfigs. Back to [index](index.md).

### `create`  ⚠️ write

Create a BackendAuthenticationConfig.

```bash
gcloud network-security backend-authentication-configs create BACKEND_AUTHENTICATION_CONFIG
gcloud network-security backend-authentication-configs create backend-authentication-config  \
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--client-certificate`, `--description`, `--labels`, `--trust-config`, `--well-known-roots`

### `delete`  ⚠️ write

Delete BackendAuthenticationConfig.

```bash
gcloud network-security backend-authentication-configs delete BACKEND_AUTHENTICATION_CONFIG
gcloud network-security backend-authentication-configs delete my-backend-authentication-config --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--etag`

### `describe`

Describe BackendAuthenticationConfig.

```bash
gcloud network-security backend-authentication-configs describe BACKEND_AUTHENTICATION_CONFIG
gcloud network-security backend-authentication-configs describe my-backend-authentication-config --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export BackendAuthenticationConfig.

```bash
gcloud network-security backend-authentication-configs export BACKEND_AUTHENTICATION_CONFIG
gcloud network-security backend-authentication-configs export my-backend-authentication-config --destination=my-backend-authentication-config.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import BackendAuthenticationConfigs.

```bash
gcloud network-security backend-authentication-configs import BACKEND_AUTHENTICATION_CONFIG
gcloud network-security backend-authentication-configs import my-backend-authentication-config --source=my-backend-authentication-config.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List BackendAuthenticationConfigs.

```bash
gcloud network-security backend-authentication-configs list
gcloud network-security backend-authentication-configs list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
