# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `remove-labels`  ⚠️ write

Remove labels from Google Compute Engine persistent disks.

```bash
gcloud compute disks remove-labels DISK_NAME (--all \| --labels)
gcloud compute disks remove-labels example-disk --labels=k0,k1
gcloud compute disks list --filter='labels.k1:v2'
```

- `--all`: If set, removes all existing key-value labels from the specified resource.
- `--labels`: Comma-separated list of label keys to remove from the resource.
- `--region`: Region of the disk to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to operate on. If not specified and the `compute/zone`…
