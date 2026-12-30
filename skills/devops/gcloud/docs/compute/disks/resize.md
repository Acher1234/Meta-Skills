# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `resize`  ⚠️ write

Resize a disk or disks.

```bash
gcloud compute disks resize DISK_NAME … --size
gcloud compute disks resize example-disk-1 --size=6TB
gcloud compute disks resize example-disk-2 example-disk-3 --size=6TB
```

- `--size`: Indicates the new size of the disks. The value must be a whole number followed…
- `--region`: Region of the disks to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disks to operate on. If not specified and the `compute/zone`…
