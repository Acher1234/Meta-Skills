# `gcloud network-management network-monitoring-providers network-paths`

A Network Path represents the hop-by-hop route and active network delivery quality between a Monitoring Point (source) and a target destination. Back to [index](index.md).

### `describe`

Describe a Network Path.

```bash
gcloud network-management network-monitoring-providers network-paths describe NETWORK_PATH
gcloud network-management network-monitoring-providers network-paths describe my-path-id --network-monitoring-provider=my-provider-id --location=global
```

- `--location`: The location id of the networkPath resource. To set the `location` attribute:…
- `--network-monitoring-provider`: The networkMonitoringProvider id of the networkPath resource. To set the…

### `list`

List Network Paths.

```bash
gcloud network-management network-monitoring-providers network-paths list --network-monitoring-provider
gcloud network-management network-monitoring-providers network-paths list --network-monitoring-provider=my-provider-id --location=global
```

- `--network-monitoring-provider`: ID of the networkMonitoringProvider or fully qualified identifier for the…
- `--location`: The location id of the networkMonitoringProvider resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
