# `gcloud storage insights inventory-reports`

Manage Cloud Storage inventory report configurations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new inventory report config.

```bash
gcloud storage insights inventory-reports create SOURCE_BUCKET_URL
gcloud storage insights inventory-reports create gs://my-bucket --destination=gs://report-bucket/save-path/
```

- `--destination`: Sets the URL of the destination bucket and path where generated reports are…

Flags: `--csv-delimiter`, `--csv-header`, `--csv-separator`, `--display-name`, `--metadata-fields`, `--parquet`, `--schedule-repeats`, `--schedule-repeats-until`, `--schedule-starts`

### `delete`  ⚠️ write

Delete an inventory report config.

```bash
gcloud storage insights inventory-reports delete REPORT_CONFIG
gcloud storage insights inventory-reports delete 1234 --location=us-central1 --project=foo
gcloud storage insights inventory-reports delete /projects/foo/locations/us-central1/reportConfigs/1234
```

- `--location`: Google Cloud location for the report-config. To set the `location` attribute:…

Flags: `--force`

### `describe`

Describe an inventory report config.

```bash
gcloud storage insights inventory-reports describe REPORT_CONFIG
gcloud storage insights inventory-reports describe 1234 --location=us-central1 --project=foo
gcloud storage insights inventory-reports describe /projects/foo/locations/us-central1/reportConfigs/1234
```

- `--location`: Google Cloud location for the report-config. To set the `location` attribute:…

### `list`

Lists all inventory report configs.

```bash
gcloud storage insights inventory-reports list
gcloud storage insights inventory-reports list --source=gs://my-bucket
gcloud storage insights inventory-reports list --source=gs://my-bucket --format="json(displayName)"
```

- `--location`: The location of the report configs.
- `--source`: Specifies URL of the source bucket that contains the inventory report…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an inventory report config.

```bash
gcloud storage insights inventory-reports update REPORT_CONFIG
gcloud storage insights inventory-reports update 1234 --location=us-central1 --project=foo --display-name=bar
gcloud storage insights inventory-reports update /projects/foo/locations/us-central1/reportConfigs/1234 --display-name=bar
```

- `--location`: Google Cloud location for the report-config. To set the `location` attribute:…
- `--display-name`: Sets the editable name of the report configuration.

Flags: `--csv-delimiter`, `--csv-header`, `--csv-separator`, `--destination`, `--metadata-fields`, `--parquet`, `--schedule-repeats`, `--schedule-repeats-until`, `--schedule-starts` (+2 more: `--help`)
