# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `start-async-replication`  ⚠️ write

Start asynchronous replication on a Compute Engine persistent disk.

```bash
gcloud compute disks start-async-replication DISK_NAME (--region \| --zone) --secondary-disk (--secondary-disk-region \| --secondary-disk-zone)
gcloud compute disks start-async-replication my-disk-1 --zone=us-east1-a --secondary-disk=my-disk-2 --secondary-disk-zone=us-west1-a
```

- `--region`: Region of the disk to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to operate on. If not specified and the `compute/zone`…
- `--secondary-disk-region`: Region of the secondary disk for asynchronous replication. Overrides the…
- `--secondary-disk`: Secondary disk for asynchronous replication. This flag is required when…
- `--secondary-disk-zone`: Zone of the secondary disk for asynchronous replication. Overrides the default…

Flags: `--secondary-disk-project`
