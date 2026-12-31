# `gcloud network-management network-monitoring-providers`

A Network Monitoring Provider manages the enablement state of the Network Insights service. Back to [index](index.md).

### `create`  ⚠️ write

Create a Network Monitoring Provider.

```bash
gcloud network-management network-monitoring-providers create NETWORK_MONITORING_PROVIDER --provider-type
gcloud network-management network-monitoring-providers create my-provider-id --location=global --provider-type=EXTERNAL
```

- `--provider-type`: Type of the NetworkMonitoringProvider. _PROVIDER_TYPE_ must be (only one value…
- `--location`: The location id of the networkMonitoringProvider resource. To set the…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Network Monitoring Provider.

```bash
gcloud network-management network-monitoring-providers delete NETWORK_MONITORING_PROVIDER
gcloud network-management network-monitoring-providers delete my-provider-id --location=global
```

- `--location`: The location id of the networkMonitoringProvider resource. To set the…

Flags: `--async`, `--force`

### `describe`

Describe a Network Monitoring Provider.

```bash
gcloud network-management network-monitoring-providers describe NETWORK_MONITORING_PROVIDER
gcloud network-management network-monitoring-providers describe my-provider-id --location=global
```

- `--location`: The location id of the networkMonitoringProvider resource. To set the…

### `generate-monitoring-point-config`  ⚠️ write

Generate a monitoring point config.

```bash
gcloud network-management network-monitoring-providers generate-monitoring-point-config NETWORK_MONITORING_PROVIDER
gcloud network-management network-monitoring-providers generate-monitoring-point-config my-provider-id --location=global
```

- `--location`: The location id of the networkMonitoringProvider resource. To set the…

### `generate-provider-access-token`  ⚠️ write

Generate a provider access token.

```bash
gcloud network-management network-monitoring-providers generate-provider-access-token NETWORK_MONITORING_PROVIDER --gcp-access-token
gcloud network-management network-monitoring-providers generate-provider-access-token my-provider-id --location=global --gcp-access-token=<GCP_ACCESS_TOKEN>
```

- `--gcp-access-token`: Google Cloud access token.
- `--location`: The location id of the networkMonitoringProvider resource. To set the…

### `list`

List Network Monitoring Providers.

```bash
gcloud network-management network-monitoring-providers list --location
gcloud network-management network-monitoring-providers list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
