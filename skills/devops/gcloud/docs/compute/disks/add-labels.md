# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `add-labels`  ⚠️ write

Add labels to Google Compute Engine persistent disks.

```bash
gcloud compute disks add-labels DISK_NAME --labels
gcloud compute disks add-labels example-disk --labels=k0=v0,k1=v1
gcloud compute disks list --filter='labels.k1:v2'
```

- `--labels`: A list of labels to add.
- `--region`: Region of the disk to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to operate on. If not specified and the `compute/zone`…
