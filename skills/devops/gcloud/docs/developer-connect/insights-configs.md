# `gcloud developer-connect insights-configs`

Manage Insights Config resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an insight config.

```bash
gcloud developer-connect insights-configs create INSIGHTS_CONFIG (--app-hub-application \| --target-projects)
gcloud developer-connect insights-configs create insights-config-name --app-hub-application=projects/my-project/locations/us-central1/applications/my-app-hub-application
gcloud developer-connect insights-configs create insights-config-name --target-projects=project1,project2
```

- `--app-hub-application`: The App Hub application to which the insight config is associated.
- `--target-projects`: A comma-separated list of target project IDs/numbers to which the insight…
- `--location`: The region of the insight config. To set the `location` attribute: * provide…

Flags: `--artifact-config`

### `delete`  ⚠️ write

Delete insightsConfigs.

```bash
gcloud developer-connect insights-configs delete INSIGHTS_CONFIG
gcloud developer-connect insights-configs delete
```

- `--location`: The location id of the insightsConfig resource. To set the `location`…

Flags: `--async`, `--etag`, `--request-id`, `--validate-only`

### `describe`

Describe insightsConfigs.

```bash
gcloud developer-connect insights-configs describe INSIGHTS_CONFIG
gcloud developer-connect insights-configs describe
```

- `--location`: The location id of the insightsConfig resource. To set the `location`…

### `list`

List insightsConfigs.

```bash
gcloud developer-connect insights-configs list --location
gcloud developer-connect insights-configs list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the configuration of an insight config.

```bash
gcloud developer-connect insights-configs update INSIGHTS_CONFIG
gcloud developer-connect insights-configs update insights-config-name --run-discovery
gcloud developer-connect insights-configs update insights-config-name --artifact-uri=us-{location}-docker.pkg.dev/my-project/my-artifact-repo/my-image --build-project={build_project}
```

- `--location`: The region of the insight config. To set the `location` attribute: * provide…
- `--run-discovery`: Sets the state of the insight config to PENDING and kicks off the discovery…
- `--artifact-uri`: Identifier for the specific artifact you want to update
- `--build-project`: The project ID of the project to where the artifact is built.
