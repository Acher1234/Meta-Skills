# `gcloud network-management network-monitoring-providers web-paths`

A Web Path represents a monitored web application or URL, assessed from a monitoring point to measure performance and availability. Back to [index](index.md).

### `describe`

Describe a Web Path.

```bash
gcloud network-management network-monitoring-providers web-paths describe WEB_PATH
gcloud network-management network-monitoring-providers web-paths describe my-web-path-id --network-monitoring-provider=my-provider-id --location=global
```

- `--location`: The location id of the webPath resource. To set the `location` attribute: *…
- `--network-monitoring-provider`: The networkMonitoringProvider id of the webPath resource. To set the…

### `list`

List Web Paths.

```bash
gcloud network-management network-monitoring-providers web-paths list --network-monitoring-provider
gcloud network-management network-monitoring-providers web-paths list --network-monitoring-provider=my-provider-id --location=global
```

- `--network-monitoring-provider`: ID of the networkMonitoringProvider or fully qualified identifier for the…
- `--location`: The location id of the networkMonitoringProvider resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
