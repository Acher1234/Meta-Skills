# `gcloud apihub plugins instances`

Manage Plugin Instance resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Plugin Instance.

```bash
gcloud apihub plugins instances create INSTANCE --actions --display-name
gcloud apihub plugins instances create --plugin-instance=my-instance --plugin=my-plugin --display-name="My Instance" --project=my-project --location=us-central1
```

- `--actions`: Required, The action status for the plugin instance. *actionId*::: This should…
- `--display-name`: The display name for this plugin instance. Max length is 255 characters.
- `--location`: The location id of the instance resource. To set the `location` attribute: *…
- `--plugin`: The plugin id of the instance resource. To set the `plugin` attribute: *…

Flags: `--additional-config`, `--api-key-config-http-element-location`, `--api-key-config-name`, `--api-key-config-secret-version`, `--async`, `--auth-config-type`, `--oauth2-client-credentials-config-id`, `--oauth2-client-credentials-config-secret-version`, `--source-environments-config`, `--source-project-id`, `--user-password-config-secret-version`, `--user-password-config-username`

### `delete`  ⚠️ write

Delete a Plugin Instance.

```bash
gcloud apihub plugins instances delete INSTANCE
gcloud apihub plugins instances delete my-instance --plugin=my-plugin --project=my-project --location=us-central1
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…
- `--plugin`: The plugin id of the instance resource. To set the `plugin` attribute: *…

Flags: `--async`

### `describe`

Describe a Plugin Instance.

```bash
gcloud apihub plugins instances describe INSTANCE
gcloud apihub plugins instances describe my-instance --plugin=my-plugin --project=my-project --location=us-central1
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…
- `--plugin`: The plugin id of the instance resource. To set the `plugin` attribute: *…

### `list`

List Plugin Instances.

```bash
gcloud apihub plugins instances list --plugin
gcloud apihub plugins instances list --plugin=my-plugin --project=my-project --location=us-central1
```

- `--plugin`: ID of the plugin or fully qualified identifier for the plugin. To set the…
- `--location`: The location id of the plugin resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `manage-source-data`  ⚠️ write

manage pluginInstances.

```bash
gcloud apihub plugins instances manage-source-data INSTANCE --action --data --data-type --relative-path
gcloud apihub plugins instances manage-source-data
```

- `--action`: Action to be performed. _ACTION_ must be one of: *delete*::: Delete data.…
- `--data`: Data to be managed.
- `--data-type`: Type of data to be managed. _DATA_TYPE_ must be one of:…
- `--relative-path`: Relative path of data being managed for a given plugin instance.
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--plugin`

### `update`  ⚠️ write

Update a Plugin Instance.

```bash
gcloud apihub plugins instances update INSTANCE
gcloud apihub plugins instances update my-instance --plugin=my-plugin --display-name="New Instance Name" --project=my-project --location=us-central1
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…
- `--plugin`: The plugin id of the instance resource. To set the `plugin` attribute: *…
- `--display-name`: The display name for this plugin instance. Max length is 255 characters.

Flags: `--actions`, `--additional-config`, `--api-key-config-http-element-location`, `--api-key-config-name`, `--api-key-config-secret-version`, `--auth-config-type`, `--oauth2-client-credentials-config-id`, `--oauth2-client-credentials-config-secret-version`, `--source-environments-config`, `--source-project-id`, `--user-password-config-secret-version`, `--user-password-config-username` (+10 more: `--help`)
