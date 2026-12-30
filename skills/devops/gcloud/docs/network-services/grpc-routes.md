# `gcloud network-services grpc-routes`

Manage Network Services GrpcRoutes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete grpc route.

```bash
gcloud network-services grpc-routes delete GRPC_ROUTE
gcloud network-services grpc-routes delete my-grpc-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a grpc route.

```bash
gcloud network-services grpc-routes describe GRPC_ROUTE
gcloud network-services grpc-routes describe my-grpc-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export grpc route.

```bash
gcloud network-services grpc-routes export GRPC_ROUTE
gcloud network-services grpc-routes export my-grpc-route --destination=my-grpc-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import grpc route.

```bash
gcloud network-services grpc-routes import GRPC_ROUTE
gcloud network-services grpc-routes import my-grpc-route --source=my-grpc-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List grpc routes.

```bash
gcloud network-services grpc-routes list --location
gcloud network-services grpc-routes list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
