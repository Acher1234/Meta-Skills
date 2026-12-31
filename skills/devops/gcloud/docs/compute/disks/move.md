# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `move`  ⚠️ write

Move a disk between zones.

```bash
gcloud compute disks move DISK_NAME --destination-zone
gcloud compute disks move example-disk-1 --zone=us-central1-b --destination-zone=us-central1-f
```

- `--destination-zone`: Target Google Cloud zone where the compute disk will be relocated to,…
- `--zone`: Zone of the disk to operate on. If not specified and the `compute/zone`…

Flags: `--async`
