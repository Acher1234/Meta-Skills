# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `delete`  ⚠️ write

Delete a Compute Engine disk.

```bash
gcloud compute disks delete DISK_NAME …
gcloud compute disks delete my-disk --zone=us-east1-a
```

- `--region`: Region of the disks to delete. If not specified, you might be prompted to…
- `--zone`: Zone of the disks to delete. If not specified and the `compute/zone` property…
