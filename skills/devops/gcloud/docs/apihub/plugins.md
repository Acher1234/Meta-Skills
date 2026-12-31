# `gcloud apihub plugins`

Manage Plugin resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Plugin.

```bash
gcloud apihub plugins create PLUGIN --display-name
gcloud apihub plugins create --plugin=my-plugin --display-name="My Plugin" --type=apigee --project=my-project --location=us-central1
```

- `--display-name`: The display name of the plugin. Max length is 50 characters (Unicode code…
- `--location`: The location id of the plugin resource. To set the `location` attribute: *…

Flags: `--actions-config`, `--auth-config-template-supported-types`, `--config-template-additional`, `--description`, `--documentation-external-uri`, `--enum-values`, `--gateway-type`, `--hosting-service-uri`, `--json-values`, `--plugin-category`, `--string-values`, `--uri-values`

### `delete`  ⚠️ write

Delete a Plugin.

```bash
gcloud apihub plugins delete PLUGIN
gcloud apihub plugins delete my-plugin --project=my-project --location=us-central1
```

- `--location`: The location id of the plugin resource. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe a Plugin.

```bash
gcloud apihub plugins describe PLUGIN
gcloud apihub plugins describe my-plugin --project=my-project --location=us-central1
```

- `--location`: The location id of the plugin resource. To set the `location` attribute: *…

### `disable`  ⚠️ write

Disable a Plugin.

```bash
gcloud apihub plugins disable PLUGIN
gcloud apihub plugins disable my-plugin --project=my-project --location=us-central1
```

- `--location`: The location id of the plugin resource. To set the `location` attribute: *…

### `enable`  ⚠️ write

Enable a Plugin.

```bash
gcloud apihub plugins enable PLUGIN
gcloud apihub plugins enable my-plugin --project=my-project --location=us-central1
```

- `--location`: The location id of the plugin resource. To set the `location` attribute: *…

### `list`

List Plugins.

```bash
gcloud apihub plugins list --location
gcloud apihub plugins list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
