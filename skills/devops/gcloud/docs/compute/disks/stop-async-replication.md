# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `stop-async-replication`  ⚠️ write

Stop async replication on a Compute Engine persistent disk.

```bash
gcloud compute disks stop-async-replication DISK_NAME
gcloud compute disks stop-async-replication my-disk-1 --zone=us-east1-a
gcloud compute disks stop-async-replication my-disk-2 --zone=us-west1-a
```

- `--region`: Region of the disk to stop async replication. If not specified, you might be…
- `--zone`: Zone of the disk to stop async replication. If not specified and the…
