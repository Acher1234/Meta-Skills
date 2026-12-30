# `gcloud apihub addons`

Manage Addon resources. Back to [index](index.md).

### `describe`

Describe an Addon.

```bash
gcloud apihub addons describe ADDON
gcloud apihub addons describe my-addon --project=my-project --location=us-central1
```

- `--location`: The location id of the addon resource. To set the `location` attribute: *…

### `list`

List Addons.

```bash
gcloud apihub addons list --location
gcloud apihub addons list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `manage-config`  ⚠️ write

Manage the Config of an Addon.

```bash
gcloud apihub addons manage-config ADDON
gcloud apihub addons manage-config system-advanced-api-security --gateway-plugin-addon-config-configs="pluginInstance=projects/my-project/locations/us-central1/plugins/system-apigee-x-and-hybrid/instances/my-instance-1,apigeeXHybridConfig={environmentFilter={allEnvironments=true}}" --gateway-plugin-addon-config-configs="pluginInstance=projects/my-project/locations/us-central1/plugins/system-edge-public-cloud/instances/my-instance-2,apigeeEdgeConfig={environmentFilter={environments=['env1']}}" --project=my-project --location=us-central1
```

- `--location`: The location id of the addon resource. To set the `location` attribute: *…
- `--gateway-plugin-addon-config-configs`: Required, The list of gateway plugin configs for which the addon is enabled.…

Flags: `--all-data-addon-config-enabled`, `--async`
