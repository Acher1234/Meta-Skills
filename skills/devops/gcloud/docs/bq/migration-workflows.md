# `gcloud bq migration-workflows`

Manage Migration Workflow resources. Back to [index](index.md).

### `create`  ⚠️ write

create migration workflows.

```bash
gcloud bq migration-workflows create --config-file --location
gcloud bq migration-workflows create --location=EU --config-file=config_file.yaml --no-async
```

- `--location`: Location of the migration workflow.
- `--config-file`: Path to the migration workflows config file.

Flags: `--async`

### `delete`  ⚠️ write

Delete migration workflows.

```bash
gcloud bq migration-workflows delete WORKFLOW
gcloud bq migration-workflows delete projects/123/locations/eu/workflows/1234
```

- `--location`: The location id of the workflow resource. To set the `location` attribute: *…

Flags: `--endpoint-mode`

### `describe`

Describe migration workflows.

```bash
gcloud bq migration-workflows describe WORKFLOW
gcloud bq migration-workflows describe projects/123/locations/eu/workflows/1234
```

- `--location`: The location id of the workflow resource. To set the `location` attribute: *…

Flags: `--endpoint-mode`

### `list`

List migration workflows.

```bash
gcloud bq migration-workflows list --location
gcloud bq migration-workflows list --location=eu
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
