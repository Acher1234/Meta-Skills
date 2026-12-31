# `gcloud network-services tls-routes`

Manage Network Services TlsRoutes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete tls route.

```bash
gcloud network-services tls-routes delete TLS_ROUTE
gcloud network-services tls-routes delete my-tls-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a tls route.

```bash
gcloud network-services tls-routes describe TLS_ROUTE
gcloud network-services tls-routes describe my-tls-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export tls route.

```bash
gcloud network-services tls-routes export TLS_ROUTE
gcloud network-services tls-routes export my-tls-route --destination=my-tls-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import tls route.

```bash
gcloud network-services tls-routes import TLS_ROUTE
gcloud network-services tls-routes import my-tls-route --source=my-tls-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List tls routes.

```bash
gcloud network-services tls-routes list --location
gcloud network-services tls-routes list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
