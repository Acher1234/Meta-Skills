# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `get-history`

Get the update history of assets that overlaps a time window.

```bash
gcloud asset get-history --asset-names --content-type (--organization \| --project) --start-time
gcloud asset get-history --project='test-project' --asset-names='//compute.googleapis.com/projects/test-project/zones/us-central1-f/instances/instance1' --start-time='2018-10-02T15:01:23.045Z' --end-time='2018-12-05T13:01:21.045Z' --content-type='resource'
gcloud asset get-history --organization='1060499660910' --asset-names='//cloudresourcemanager.googleapis.com/projects/10179387634' --start-time='2018-10-02T15:01:23.045Z' --end-time='2018-12-05T13:01:21.045Z' --content-type='iam-policy'
```

- `--project`: The project which is the root asset. The Google Cloud project ID to use for…
- `--asset-names`: A list of full names of the assets to get the history for. For more…
- `--start-time`: Start time of the time window (inclusive) for the asset history. Must be after…
- `--content-type`: Asset content type. Specifying `resource` will export resource metadata,…
- `--organization`: The ID of the organization which is the root asset.

Flags: `--end-time`, `--relationship-types`
