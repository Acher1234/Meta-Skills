# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `export`

Export the cloud assets to Google Cloud Storage/BigQuery.

```bash
gcloud asset export (--output-path \| --output-path-prefix) (--folder \| --organization \| --project)
gcloud asset export --project='test-project' --asset-types='compute.googleapis.com/Disk' --snapshot-time='2019-03-05T00:00:00Z' --output-path='gs://bucket-name/object-name' --content-type='resource'
gcloud asset export --project='test-project' --asset-types='compute.googleapis.com/Disk' --snapshot-time='2019-03-05T00:00:00Z' --bigquery-table='projects/projectId/datasets/datasetId/tables/table_name' --output-bigquery-force --content-type='resource'
```

- `--folder`: The ID of the folder which is the root asset.
- `--organization`: The ID of the organization which is the root asset.
- `--output-path-prefix`: Google Cloud Storage URI where the results will go. URI must start with…
- `--project`: The project which is the root asset. The Google Cloud project ID to use for…
- `--output-path`: Google Cloud Storage URI where the results will go. URI must start with…

Flags: `--asset-types`, `--bigquery-dataset`, `--bigquery-table`, `--content-type`, `--output-bigquery-force`, `--partition-key`, `--per-asset-type`, `--relationship-types`, `--snapshot-time`
