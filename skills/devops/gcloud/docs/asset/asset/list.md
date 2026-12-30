# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `list`

List the Cloud assets.

```bash
gcloud asset list (--folder \| --organization \| --project)
gcloud asset list --project='test-project' --asset-types='compute.googleapis.com/Disk' --snapshot-time='2019-03-05T00:00:00Z'
```

- `--folder`: The ID of the folder which is the root asset.
- `--organization`: The ID of the organization which is the root asset.
- `--project`: The project which is the root asset. The Google Cloud project ID to use for…
- `--asset-types`: A list of asset types (i.e., "compute.googleapis.com/Disk") to take a…
- `--snapshot-time`: Timestamp to take a snapshot on assets. This can only be a current or past…

Flags: `--content-type`, `--filter`, `--limit`, `--page-size`, `--relationship-types`, `--sort-by`
