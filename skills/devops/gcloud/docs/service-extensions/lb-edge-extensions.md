# `gcloud service-extensions lb-edge-extensions`

Manage Service Extensions `LbEdgeExtension` resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an `LbEdgeExtension` resource.

```bash
gcloud service-extensions lb-edge-extensions delete LB_EDGE_EXTENSION
gcloud service-extensions lb-edge-extensions delete my-edge-extension --location=global
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

Flags: `--async`

### `describe`

Describe an `LbEdgeExtension` resource.

```bash
gcloud service-extensions lb-edge-extensions describe LB_EDGE_EXTENSION
gcloud service-extensions lb-edge-extensions describe my-edge-extension --location=global
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

### `import`  ⚠️ write

Import an `LbEdgeExtension` resource.

```bash
gcloud service-extensions lb-edge-extensions import LB_EDGE_EXTENSION
gcloud service-extensions lb-edge-extensions import my-edge-extension --source=my-edge-extension.yaml --location=global
```

- `--location`: Cloud region in which the resource is located. To set the `location`…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List `LbEdgeExtension` resources.

```bash
gcloud service-extensions lb-edge-extensions list --location
gcloud service-extensions lb-edge-extensions list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
