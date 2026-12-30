# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `describe`

Describe a Compute Engine disk.

```bash
gcloud compute disks describe DISK_NAME
gcloud compute disks describe my-disk --zone=us-east1-a
```

- `--region`: Region of the disk to describe. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to describe. If not specified and the `compute/zone` property…
