# `gcloud service-extensions lb-route-extensions`

Manage Service Extensions `LbRouteExtension` resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an `LbRouteExtension` resource.

```bash
gcloud service-extensions lb-route-extensions delete LB_ROUTE_EXTENSION
gcloud service-extensions lb-route-extensions delete my-route-extension --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

Flags: `--async`

### `describe`

Describe an `LbRouteExtension` resource.

```bash
gcloud service-extensions lb-route-extensions describe LB_ROUTE_EXTENSION
gcloud service-extensions lb-route-extensions describe my-route-extension --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

### `import`  ⚠️ write

Import an `LbRouteExtension` resource.

```bash
gcloud service-extensions lb-route-extensions import LB_ROUTE_EXTENSION
gcloud service-extensions lb-route-extensions import my-route-extension --source=my-route-extension.yaml --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List `LbRouteExtension` resources.

```bash
gcloud service-extensions lb-route-extensions list --location
gcloud service-extensions lb-route-extensions list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
