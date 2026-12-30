# `gcloud network-services tcp-routes`

Manage Network Services TcpRoutes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete tcp route.

```bash
gcloud network-services tcp-routes delete TCP_ROUTE
gcloud network-services tcp-routes delete my-tcp-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a TCP route.

```bash
gcloud network-services tcp-routes describe TCP_ROUTE
gcloud network-services tcp-routes describe my-tcp-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export tcp route.

```bash
gcloud network-services tcp-routes export TCP_ROUTE
gcloud network-services tcp-routes export my-tcp-route --destination=my-tcp-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import tcp route.

```bash
gcloud network-services tcp-routes import TCP_ROUTE
gcloud network-services tcp-routes import my-tcp-route --source=my-tcp-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List tcp routes.

```bash
gcloud network-services tcp-routes list --location
gcloud network-services tcp-routes list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
