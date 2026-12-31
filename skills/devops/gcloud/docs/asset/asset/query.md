# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `query`

Query the Cloud assets.

```bash
gcloud asset query (--folder \| --organization \| --project) (--job-reference \| --statement)
gcloud asset query --project='test-project' --statement='SELECT * FROM compute_googleapis_com_Instance'
gcloud asset query --project='test-project' --job-reference=<job-reference-from>
```

- `--folder`: The ID of the folder which is the root asset.
- `--organization`: The ID of the organization which is the root asset.
- `--project`: The project which is the root asset. The Google Cloud project ID to use for…
- `--statement`: A BigQuery Standard SQL compatible statement. If the query execution finishes…
- `--job-reference`: Reference to the query job, which is from the previous call.

Flags: `--bigquery-dataset`, `--bigquery-table`, `--end-time`, `--page-size`, `--page-token`, `--snapshot-time`, `--start-time`, `--timeout`, `--write-disposition`
