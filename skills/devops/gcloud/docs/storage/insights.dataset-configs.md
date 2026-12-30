# `gcloud storage insights dataset-configs`

Manage Cloud Storage Insights dataset configurations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new dataset config for Insights.

```bash
gcloud storage insights dataset-configs create DATASET_CONFIG_NAME (--enable-organization-scope) --location --organization --retention-period-days
gcloud storage insights dataset-configs create my_config --location=us-central1
gcloud storage insights dataset-configs create my_config --location=us-central1
```

- `--location`: Provide location of the dataset config.
- `--enable-organization-scope`: If passed, the dataset config will be enabled on the organization.
- `--organization`: Provide the source organization number.
- `--retention-period-days`: Provide retention period for the config.

Flags: `--activity-data-retention-period-days`, `--auto-add-new-buckets`, `--description`, `--exclude-bucket-names`, `--exclude-bucket-prefix-regexes`, `--exclude-source-locations`, `--identity`, `--include-bucket-names`, `--include-bucket-prefix-regexes`, `--include-source-locations`, `--source-folders`, `--source-folders-file`, `--source-projects`, `--source-projects-file`

### `create-link`  ⚠️ write

Create a link to a BigQuery instance.

```bash
gcloud storage insights dataset-configs create-link DATASET_CONFIG
gcloud storage insights dataset-configs create-link my_config --location=us-central1
gcloud storage insights dataset-configs create-link projects/foo/locations/us-central1/datasetConfigs/my_config
```

- `--location`: Insights supported Google Cloud location for the dataset-config. To set the…

### `delete`  ⚠️ write

Delete dataset config for Insights.

```bash
gcloud storage insights dataset-configs delete DATASET_CONFIG
gcloud storage insights dataset-configs delete my_config --location=us-central1
gcloud storage insights dataset-configs delete my_config --location=us-central1 --auto-delete-link
```

- `--location`: Insights supported Google Cloud location for the dataset-config. To set the…
- `--auto-delete-link`: Delete the BigQuery instance links before the config gets deleted explicitly.

Flags: `--force`

### `delete-link`  ⚠️ write

Delete a link to a BigQuery instance.

```bash
gcloud storage insights dataset-configs delete-link DATASET_CONFIG
gcloud storage insights dataset-configs delete-link my_config --location=us-central1
gcloud storage insights dataset-configs delete-link projects/foo/locations/us-central1/datasetConfigs/my_config
```

- `--location`: Insights supported Google Cloud location for the dataset-config. To set the…

### `describe`

Describe dataset config for Insights.

```bash
gcloud storage insights dataset-configs describe DATASET_CONFIG
gcloud storage insights dataset-configs describe my_config --location=us-central1
gcloud storage insights dataset-configs describe projects/foo/locations/us-central1/datasetConfigs/my_config
```

- `--location`: Insights supported Google Cloud location for the dataset-config. To set the…

### `list`

List returns all the Insights dataset configs for given location.

```bash
gcloud storage insights dataset-configs list
gcloud storage insights dataset-configs list
gcloud storage insights dataset-configs list --location=us-central1
```

- `--location`: Provide location of the dataset config.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a dataset config for Insights.

```bash
gcloud storage insights dataset-configs update DATASET_CONFIG
gcloud storage insights dataset-configs update my_config --location=us-central1 --description="a user provided description"
gcloud storage insights dataset-configs update projects/foo/locations/us-central1/datasetConfigs/my_config
```

- `--location`: Insights supported Google Cloud location for the dataset-config. To set the…
- `--description`: Description for dataset config.

Flags: `--activity-data-retention-period-days`, `--auto-add-new-buckets`, `--enable-organization-scope`, `--exclude-bucket-names`, `--exclude-bucket-prefix-regexes`, `--exclude-source-locations`, `--include-bucket-names`, `--include-bucket-prefix-regexes`, `--include-source-locations`, `--retention-period-days`, `--source-folders`, `--source-folders-file`, `--source-projects`, `--source-projects-file`
