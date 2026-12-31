# `gcloud service-extensions lb-traffic-extensions`

Manage Service Extensions `LbTrafficExtension` resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an `LbTrafficExtension` resource.

```bash
gcloud service-extensions lb-traffic-extensions delete LB_TRAFFIC_EXTENSION
gcloud service-extensions lb-traffic-extensions delete my-traffic-extension --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

Flags: `--async`

### `describe`

Describe an `LbTrafficExtension` resource.

```bash
gcloud service-extensions lb-traffic-extensions describe LB_TRAFFIC_EXTENSION
gcloud service-extensions lb-traffic-extensions describe my-traffic-extension --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

### `import`  ⚠️ write

Import an `LbTrafficExtension` resource.

```bash
gcloud service-extensions lb-traffic-extensions import LB_TRAFFIC_EXTENSION
gcloud service-extensions lb-traffic-extensions import my-traffic-extension --source=my-traffic-extension.yaml --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List `LbTrafficExtension` resources.

```bash
gcloud service-extensions lb-traffic-extensions list --location
gcloud service-extensions lb-traffic-extensions list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
