# `gcloud developer-connect insights-configs deployment-events`

Manage Deployment Event resources. Back to [index](index.md).

### `describe`

Describe a deploymentEvent.

```bash
gcloud developer-connect insights-configs deployment-events describe DEPLOYMENT_EVENT
gcloud developer-connect insights-configs deployment-events describe projects/PROJECT/locations/LOCATION/insightsConfigs/INSIGHTS_CONFIG/deploymentEvents/DEPLOYMENT_EVENT
```

- `--location`: The location id of the deploymentEvent resource. To set the `location`…

Flags: `--insights-config`, `--show-details`

### `list`

List deploymentEvents.

```bash
gcloud developer-connect insights-configs deployment-events list --insights-config
gcloud developer-connect insights-configs deployment-events list
```

- `--insights-config`: ID of the insightsConfig or fully qualified identifier for the insightsConfig.…
- `--location`: The location id of the insightsConfig resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
